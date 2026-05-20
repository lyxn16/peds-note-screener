import csv

FILE_PATH = "data/screening_results.csv"


def normalize_bool(x):
    x = str(x).strip().lower()
    if x in ["true", "yes"]:
        return "yes"
    elif x in ["false", "no"]:
        return "no"
    else:
        return "unknown"


def compute_accuracy(rows, gold_col, pred_col, is_bool=True):
    total = 0
    correct = 0

    for row in rows:
        gold = row.get(gold_col, "")
        pred = row.get(pred_col, "")

        if is_bool:
            gold = normalize_bool(gold)
            pred = normalize_bool(pred)
        else:
            gold = str(gold).strip().lower()
            pred = str(pred).strip().lower()

        if pred == "unknown":
            continue

        total += 1
        if gold == pred:
            correct += 1

    return correct, total


def main():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    print("\n===== EVALUATION RESULTS =====\n")

    tasks = [
        ("Anxiety", "gold_anxiety_present", "pred_anxiety_present", True),
        ("Depression", "gold_depression_present", "pred_depression_present", True),
        ("Existing Care", "gold_has_existing_care", "pred_has_existing_care", True),
        ("Severity", "gold_severity", "pred_severity", False),
    ]

    for name, gold_col, pred_col, is_bool in tasks:
        correct, total = compute_accuracy(rows, gold_col, pred_col, is_bool=is_bool)
        acc = correct / total if total > 0 else 0
        print(f"{name} Accuracy: {correct}/{total} = {acc:.2f}")

    print("\n==============================\n")


if __name__ == "__main__":
    main()