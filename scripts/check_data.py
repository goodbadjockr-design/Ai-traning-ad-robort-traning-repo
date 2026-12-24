"""Data check karo: JSON sahi hai, field bhare hain, duplicate aur
train-test overlap to nahi hai.

Overlap matlab ek hi sawal train aur test dono me — aisa ho to test ka
number jhootha badh jata hai, isliye ye galti pakdi jati hai.

Chalao:  python scripts/check_data.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [ROOT / "data" / "train.jsonl", ROOT / "data" / "test.jsonl"]
REQUIRED = ("question", "answer", "topic")


def normalize(text):
    """Sawal ko milaane layak banao: chhote akshar, nishan hatao, extra space hatao."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", str(text).lower())).strip()


def check(path):
    galtiyan = []
    rows = []
    topics = {}
    seen = {}  # normalized sawal -> pehli line number
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as e:
            galtiyan.append(f"{path.name} line {number}: JSON galat hai ({e})")
            continue
        for field in REQUIRED:
            if not str(row.get(field, "")).strip():
                galtiyan.append(f"{path.name} line {number}: '{field}' khaali hai")
        key = normalize(row.get("question", ""))
        if key:
            if key in seen:
                galtiyan.append(
                    f"{path.name} line {number}: duplicate sawal hai "
                    f"(pehle line {seen[key]} par tha): {row.get('question')}"
                )
            else:
                seen[key] = number
        topic = row.get("topic", "?")
        topics[topic] = topics.get(topic, 0) + 1
        rows.append(row)
    print(f"{path.name}: {len(rows)} example, topic: {topics}")
    return rows, galtiyan


def main():
    sab_galtiyan = []
    data = {}
    for path in FILES:
        if not path.exists():
            print(f"File nahi mili: {path}")
            return 1
        rows, galtiyan = check(path)
        data[path.name] = rows
        sab_galtiyan += galtiyan

    # Train-test overlap: test ka sawal train me nahi hona chahiye
    train_questions = {normalize(r["question"]) for r in data["train.jsonl"]}
    for number, row in enumerate(data["test.jsonl"], 1):
        if normalize(row["question"]) in train_questions:
            sab_galtiyan.append(
                f"test.jsonl line {number}: ye sawal train me bhi hai (overlap): "
                f"{row['question']}"
            )

    if sab_galtiyan:
        print("\nGaltiyan mili:")
        for g in sab_galtiyan:
            print("-", g)
        return 1
    print("\nSab data sahi hai. Duplicate nahi, train-test overlap nahi.")
    print("Training ke liye taiyaar hai.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
