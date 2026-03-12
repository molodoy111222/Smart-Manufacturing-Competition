import time
import requests
from typing import List, Dict


class SiliconFlowClient:
    def __init__(self, api_key: str, base_url: str, model: str, timeout_s: int = 240):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout_s = timeout_s

    def chat(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 3000,
        temperature: float = 0.2,
        max_retries: int = 3,
        retry_wait_s: int = 8,
    ) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "stream": False,
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        last_err = None

        for attempt in range(1, max_retries + 1):
            try:
                resp = requests.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=self.timeout_s,
                )
                resp.raise_for_status()

                data = resp.json()
                return data["choices"][0]["message"]["content"]

            except requests.exceptions.ReadTimeout as e:
                last_err = e
                print(f"⚠️ 第 {attempt}/{max_retries} 次请求超时（ReadTimeout）...")
            except requests.exceptions.ConnectionError as e:
                last_err = e
                print(f"⚠️ 第 {attempt}/{max_retries} 次连接失败（ConnectionError）...")
            except requests.exceptions.HTTPError as e:
                # HTTP 错误一般也可以重试一次，但如果多次都失败就抛出
                last_err = e
                print(f"⚠️ 第 {attempt}/{max_retries} 次 HTTP 错误：{e}")
            except Exception as e:
                last_err = e
                print(f"⚠️ 第 {attempt}/{max_retries} 次未知错误：{e}")

            if attempt < max_retries:
                print(f"⏳ {retry_wait_s} 秒后重试...")
                time.sleep(retry_wait_s)

        raise RuntimeError(f"LLM 请求失败，已重试 {max_retries} 次。最后错误：{last_err}")