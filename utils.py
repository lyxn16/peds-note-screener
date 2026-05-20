import json
from pathlib import Path


def save_json(data, path: str):
    Path(path).write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def load_json(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def safe_json_loads(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None