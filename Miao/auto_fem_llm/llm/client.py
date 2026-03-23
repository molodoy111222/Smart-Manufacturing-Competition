import requests
from config import DEEPSEEK_API_KEY, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL


class LLMClient:
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.base_url = DEEPSEEK_BASE_URL.rstrip("/")
        self.model = DEEPSEEK_MODEL

        if not self.api_key:
            raise ValueError("DEEPSEEK_API_KEY is not set. Please check your .env file.")

    def chat(self, system_prompt: str, user_prompt: str) -> str:
        url = f"{self.base_url}/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "temperature": 0,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
        }

        print(f"Requesting DeepSeek: {url}")
        print(f"Model: {self.model}")

        try:
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=(10, 40),
            )
            print(f"HTTP status: {response.status_code}")
            response.raise_for_status()
        except requests.exceptions.ConnectTimeout:
            raise RuntimeError("DeepSeek connection timed out. Please check your network.")
        except requests.exceptions.ReadTimeout:
            raise RuntimeError("DeepSeek response timed out. The model may be slow or network unstable.")
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"DeepSeek request failed: {e}") from e

        try:
            data = response.json()
        except ValueError as e:
            raise RuntimeError(f"DeepSeek did not return valid JSON: {response.text}") from e

        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as e:
            raise ValueError(f"Unexpected DeepSeek response format: {data}") from e