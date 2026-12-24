"""Data check karo: har line sahi JSON hai ya nahi, question/answer/topic hai ya nahi.

Chalao:  python scripts/check_data.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [ROOT / "data" / "train.jsonl", ROOT / "data" / "test.jsonl"]
REQUIRED = ("question", "answer", "topic")


def check(path):
    galtiyan = []
    count = 0
    topics = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        count += 1
        try:
            row = json.loads(line)
        except json.JSONDecodeError as e:
            galtiyan.append(f"{path.name} line {number}: JSON galat hai ({e})")
            continue
        for field in REQUIRED:
            if not str(row.get(field, "")).strip():
                galtiyan.append(f"{path.name} line {number}: '{field}' khaali hai")
        topic = row.get("topic", "?")
        topics[topic] = topics.get(topic, 0) + 1
    print(f"{path.name}: {count} example, topic: {topics}")
    return galtiyan


def main():
    sab_galtiyan = []
    for path in FILES:
        if not path.exists():
            print(f"File nahi mili: {path}")
            return 1
        sab_galtiyan += check(path)
    if sab_galtiyan:
        print("\nGaltiyan mili:")
        for g in sab_galtiyan:
            print("-", g)
        return 1
    print("\nSab data sahi hai. Training ke liye taiyaar hai.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
