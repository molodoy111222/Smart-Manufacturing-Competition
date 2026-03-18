from openai import OpenAI
import httpx
from tenacity import retry, wait_fixed, stop_after_attempt

# ===== 临时强制写死，排查用 =====
FORCED_DASHSCOPE_API_KEY = "sk-1cb28c7a97c74210b9422c6f98874442"
FORCED_QWEN_MODEL = "qwen3.5-plus"
FORCED_QWEN_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"


class QwenClient:
    def __init__(self):
        api_key = FORCED_DASHSCOPE_API_KEY.strip()
        model = FORCED_QWEN_MODEL.strip()
        base_url = FORCED_QWEN_BASE_URL.strip()

        if not api_key:
            raise ValueError("FORCED_DASHSCOPE_API_KEY is empty.")

        print("QwenClient using forced API key:", bool(api_key))
        print("Forced API key length:", len(api_key))
        print("Model:", model)
        print("Base URL:", base_url)

        # 客户端初始化时，增加超时时间
        http_client = httpx.Client(
            trust_env=False,
            timeout=httpx.Timeout(180.0),  # 设置超时时间为180秒
        )

        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            http_client=http_client,
        )
        self.model = model

    @retry(wait=wait_fixed(5), stop=stop_after_attempt(3))  # 重试机制，最多重试3次
    def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.2) -> str:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        try:
            # 调用模型接口生成回答
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                extra_body={"enable_thinking": True},
                stream=False,
            )
            return completion.choices[0].message.content
        except httpx.ReadTimeout as e:
            print(f"Error: {e}. Retrying...")
            raise
        except Exception as e:
            print(f"Request failed with error: {e}")
            raise