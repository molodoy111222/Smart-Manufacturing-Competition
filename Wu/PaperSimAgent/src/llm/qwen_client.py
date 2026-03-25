from openai import OpenAI
import httpx
from tenacity import retry, wait_fixed, stop_after_attempt

from src.settings import DASHSCOPE_API_KEY, QWEN_BASE_URL, QWEN_MODEL, DEBUG


class QwenClient:
    def __init__(self):
        api_key = DASHSCOPE_API_KEY.strip()
        model = QWEN_MODEL.strip()
        base_url = QWEN_BASE_URL.strip()

        if not api_key:
            raise ValueError(
                "DASHSCOPE_API_KEY is empty. Set it in .env or in the environment."
            )

        if DEBUG:
            print("QwenClient configured:", bool(api_key), model, base_url)

        http_client = httpx.Client(
            trust_env=False,
            timeout=httpx.Timeout(180.0),
        )

        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            http_client=http_client,
        )
        self.model = model

    @retry(wait=wait_fixed(5), stop=stop_after_attempt(3))
    def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.2) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        try:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                extra_body={"enable_thinking": True},
                stream=False,
            )
            return completion.choices[0].message.content
        except httpx.ReadTimeout as e:
            if DEBUG:
                print(f"Read timeout: {e}. Retrying...")
            raise
        except Exception as e:
            if DEBUG:
                print(f"Request failed with error: {e}")
            raise
