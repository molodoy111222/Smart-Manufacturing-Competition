from __future__ import annotations

import json
import os
import time
from pathlib import Path
from urllib import error, request

from .models import AgentSettings

TRUNCATION_NOTICE = (
    "[HR Notice] \u8fd9\u6761\u56de\u7b54\u56e0\u4e3a\u957f\u5ea6\u4e0a\u9650\u88ab\u622a\u65ad\u4e86\u3002"
    "\u4f60\u53ef\u4ee5\u76f4\u63a5\u56de\u590d\u201c\u7ee7\u7eed\u201d\uff0c"
    "\u6211\u4f1a\u4ece\u521a\u624d\u7684\u4f4d\u7f6e\u5f80\u4e0b\u63a5\u3002"
)


def _load_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


class OpenAICompatClient:
    def __init__(
        self,
        api_key: str = "",
        base_url: str = "",
        model: str = "",
        timeout_s: int = 180,
        max_retries: int = 3,
        retry_backoff_s: float = 1.5,
    ) -> None:
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.model = model.strip()
        self.timeout_s = int(timeout_s)
        self.max_retries = max(0, int(max_retries))
        self.retry_backoff_s = max(0.2, float(retry_backoff_s))

    @classmethod
    def from_runtime(cls, root: Path, settings: AgentSettings) -> "OpenAICompatClient":
        disable = os.getenv("HR_LLM_DISABLE", "").strip().lower() in {"1", "true", "yes"}
        if disable:
            return cls(api_key="", base_url="", model="", timeout_s=8, max_retries=0)

        env_values: dict[str, str] = {}
        for candidate in [root / ".env", root.parent / "LLM_RAG_ESSAY" / ".env"]:
            env_values.update(_load_env_file(candidate))

        def _pick(*keys: str, default: str = "") -> str:
            for key in keys:
                value = os.getenv(key) or env_values.get(key)
                if value:
                    return str(value)
            return default

        api_key = _pick("HR_LLM_API_KEY", "SILICONFLOW_API_KEY", "OPENAI_API_KEY", default="")
        base_url = _pick("HR_LLM_BASE_URL", "BASE_URL", default=settings.llm_base_url)
        model = _pick("HR_LLM_MODEL", "MODEL", default=settings.llm_model)
        timeout = int(_pick("HR_LLM_TIMEOUT_S", default=str(settings.llm_timeout_s)) or settings.llm_timeout_s)
        timeout = max(8, timeout)
        max_retries = int(_pick("HR_LLM_MAX_RETRIES", default="3") or 3)
        retry_backoff_s = float(_pick("HR_LLM_RETRY_BACKOFF_S", default="1.5") or 1.5)
        return cls(
            api_key=api_key,
            base_url=base_url,
            model=model,
            timeout_s=timeout,
            max_retries=max_retries,
            retry_backoff_s=retry_backoff_s,
        )

    @property
    def available(self) -> bool:
        return bool(self.api_key and self.base_url and self.model)

    def _is_retryable_exception(self, exc: Exception) -> bool:
        if isinstance(exc, TimeoutError):
            return True
        if isinstance(exc, error.HTTPError):
            return exc.code in {408, 409, 425, 429, 500, 502, 503, 504}
        if isinstance(exc, error.URLError):
            return True
        if isinstance(exc, json.JSONDecodeError):
            return True
        if isinstance(exc, ConnectionError):
            return True
        if isinstance(exc, OSError):
            return True
        return False

    def _retry_delay_s(self, attempt_index: int, exc: Exception) -> float:
        if isinstance(exc, error.HTTPError):
            retry_after = exc.headers.get("Retry-After") if getattr(exc, "headers", None) else None
            if retry_after:
                try:
                    return max(0.2, float(retry_after))
                except ValueError:
                    pass
        return min(8.0, self.retry_backoff_s * (2**attempt_index))

    def chat(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
        max_tokens: int = 1200,
        timeout_s: int | None = None,
    ) -> str:
        if not self.available:
            raise RuntimeError("LLM client is not configured.")

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        req = request.Request(
            url=f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        last_exc: Exception | None = None
        request_timeout = max(8, int(timeout_s if timeout_s is not None else self.timeout_s))
        for attempt in range(self.max_retries + 1):
            try:
                with request.urlopen(req, timeout=request_timeout) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                choices = data.get("choices") or []
                if not choices:
                    raise ValueError("LLM response missing choices.")
                content = choices[0]["message"]["content"]
                finish_reason = choices[0].get("finish_reason")
                if finish_reason == "length":
                    content = content.rstrip() + "\n\n" + TRUNCATION_NOTICE
                return content
            except Exception as exc:
                last_exc = exc
                if attempt >= self.max_retries or not self._is_retryable_exception(exc):
                    raise
                time.sleep(self._retry_delay_s(attempt, exc))

        if last_exc is not None:
            raise last_exc
        raise RuntimeError("LLM request failed without a captured exception.")
