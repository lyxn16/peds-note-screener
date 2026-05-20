import os
from openai import OpenAI
from dotenv import load_dotenv

from prompts import GEN_PROMPT
from utils import save_json, safe_json_loads

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_json_text(raw: str) -> str:
    raw = raw.strip()

    if raw.startswith("```"):
        lines = raw.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        raw = "\n".join(lines).strip()

        if raw.lower().startswith("json"):
            raw = raw[4:].strip()

    start = raw.find("[")
    end = raw.rfind("]")

    if start != -1 and end != -1 and end > start:
        return raw[start:end + 1]

    return raw


def main():
    response = client.chat.completions.create(
        model="gpt-4.1",
        temperature=0.8,
        messages=[
            {"role": "system", "content": "You generate synthetic clinical notes for research prototyping."},
            {"role": "user", "content": GEN_PROMPT},
        ],
    )

    raw = response.choices[0].message.content.strip()

    print("\n===== RAW MODEL OUTPUT =====\n")
    print(raw)
    print("\n===== END RAW OUTPUT =====\n")

    cleaned = extract_json_text(raw)
    notes = safe_json_loads(cleaned)

    if notes is None:
        raise ValueError("Model did not return valid JSON for synthetic notes.")

    save_json(notes, "data/synthetic_notes.json")
    print("Saved synthetic notes to data/synthetic_notes.json")


if __name__ == "__main__":
    main()