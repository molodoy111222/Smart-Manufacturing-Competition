from openai import OpenAI
from src.settings import DASHSCOPE_API_KEY, QWEN_MODEL, QWEN_BASE_URL


class QwenClient:
    def __init__(self):
        if not DASHSCOPE_API_KEY:
            raise ValueError("DASHSCOPE_API_KEY is empty. Please set it in .env or environment variables.")

        self.client = OpenAI(
            api_key=DASHSCOPE_API_KEY,
            base_url=QWEN_BASE_URL,
        )
        self.model = QWEN_MODEL

    def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.2) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        completion = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature,
            extra_body={"enable_thinking": True},
            stream=False,
        )

        return completion.choices[0].message.content