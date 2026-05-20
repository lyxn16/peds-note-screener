import os
import csv
from openai import OpenAI
from dotenv import load_dotenv

from prompts import SCREEN_SYSTEM_PROMPT
from utils import load_json, safe_json_loads

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

ALLOWED_SEVERITY = {"none", "mild", "moderate", "severe"}


def extract_json_text(raw: str) -> str:
    raw = raw.strip()

    if raw.startswith("```"):
        lines = raw.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        raw = "\n".join(lines).strip()

        if raw.lower().startswith("json"):
            raw = raw[4:].strip()

    start_obj = raw.find("{")
    end_obj = raw.rfind("}")

    if start_obj != -1 and end_obj != -1 and end_obj > start_obj:
        return raw[start_obj:end_obj + 1]

    return raw


def classify_note(note_text: str):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SCREEN_SYSTEM_PROMPT},
            {"role": "user", "content": f"Clinical note:\n{note_text}"},
        ],
    )

    raw = response.choices[0].message.content.strip()
    cleaned = extract_json_text(raw)
    parsed = safe_json_loads(cleaned)

    if parsed is None:
        print("\n===== RAW SCREEN OUTPUT =====\n")
        print(raw)
        print("\n===== END RAW SCREEN OUTPUT =====\n")
        return {
            "anxiety_present": "unknown",
            "depression_present": "unknown",
            "severity": "unknown",
            "has_existing_care": "unknown",
            "evidence": raw[:200],
            "confidence": "low",
        }

    if parsed.get("severity") not in ALLOWED_SEVERITY:
        parsed["severity"] = "unknown"

    return parsed


def main():
    notes = load_json("data/synthetic_notes.json")
    rows = []

    for item in notes:
        pred = classify_note(item["note_text"])
        rows.append({
            "note_id": item.get("note_id", ""),
            "primary_condition": item.get("primary_condition", ""),
            "note_text": item.get("note_text", ""),
            "gold_anxiety_present": item.get("gold_anxiety_present", ""),
            "gold_depression_present": item.get("gold_depression_present", ""),
            "gold_severity": item.get("gold_severity", ""),
            "gold_has_existing_care": item.get("gold_has_existing_care", ""),
            "pred_anxiety_present": pred.get("anxiety_present", ""),
            "pred_depression_present": pred.get("depression_present", ""),
            "pred_severity": pred.get("severity", ""),
            "pred_has_existing_care": pred.get("has_existing_care", ""),
            "evidence": pred.get("evidence", ""),
            "confidence": pred.get("confidence", ""),
        })

    with open("data/screening_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("Saved screening results to data/screening_results.csv")


if __name__ == "__main__":
    main()