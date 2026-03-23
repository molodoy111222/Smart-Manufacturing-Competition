import json
from pathlib import Path
from llm.client import LLMClient
from schemas.experiment_schema import ExperimentData


def load_prompt(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


class ExperimentExtractor:
    def __init__(self):
        self.client = LLMClient()
        self.system_prompt = load_prompt("prompts/system_prompt.txt")
        self.user_template = load_prompt("prompts/extraction_prompt.txt")

    def extract(self, text: str) -> ExperimentData:
        user_prompt = self.user_template.replace("{{TEXT}}", text)
        raw = self.client.chat(self.system_prompt, user_prompt)
        cleaned = self._clean_llm_output(raw)

        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(
                "LLM output is not valid JSON.\n"
                f"Raw output:\n{raw}\n\n"
                f"Cleaned output:\n{cleaned}"
            ) from e

        return ExperimentData.model_validate(data)

    @staticmethod
    def _clean_llm_output(raw: str) -> str:
        text = raw.strip()

        if text.startswith("```"):
            lines = text.splitlines()

            if lines and lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]

            text = "\n".join(lines).strip()

        return text