import json
from pathlib import Path

def load_template_index(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def retrieve_template(shape: str, task: str, index_path: str):
    items = load_template_index(index_path)
    for item in items:
        if item["shape"] == shape and item["task"] == task:
            return item["template"]
    return None