"""Chhota training demo: train.jsonl se seekho, test.jsonl par pariksha lo.

Ye asal badi AI training nahi hai. Ye sirf dikhata hai ki training ka
chakkar kaisa hota hai: data -> seekhna -> test par number (accuracy).
Asal ChatGPT-level training bade data aur hazaaron GPU par hoti hai.

Chalao:  python scripts/train.py
"""
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Aam shabd jo har sawal me aate hain, inhe seekhne me mat gino
STOP = {"kya", "hai", "hota", "hoti", "me", "ka", "ki", "ke", "se", "par",
        "kaise", "kab", "kahan", "kis", "ko", "aur", "ya", "to", "bhi",
        "hain", "ho", "kar", "karte", "karta", "aata", "aati", "do"}


def load(name):
    path = ROOT / "data" / name
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def train(rows):
    """Har topic ke khaas shabd seekho. Jo shabd kam topic me aaye, uska wazan zyada."""
    counts = defaultdict(Counter)
    topic_of_word = defaultdict(set)
    for row in rows:
        for w in set(words(row["question"] + " " + row["answer"])):
            topic_of_word[w].add(row["topic"])
        for w in words(row["question"] + " " + row["answer"]):
            counts[row["topic"]][w] += 1
    total_topics = len(counts)
    model = {}
    for topic, counter in counts.items():
        model[topic] = {
            w: c * math.log(1 + total_topics / len(topic_of_word[w]))
            for w, c in counter.items()
        }
    return model


def predict(model, question):
    scores = Counter()
    for w in words(question):
        for topic, weights in model.items():
            scores[topic] += weights.get(w, 0)
    return scores.most_common(1)[0][0] if scores else "?"


def main():
    train_rows = load("train.jsonl")
    test_rows = load("test.jsonl")
    print(f"Train example: {len(train_rows)}, Test example: {len(test_rows)}")

    model = train(train_rows)
    print(f"Model ne {len(model)} topic seekhe: {sorted(model)}")

    sahi = 0
    for row in test_rows:
        guess = predict(model, row["question"])
        ok = guess == row["topic"]
        sahi += ok
        print(f"{'SAHI ' if ok else 'GALAT'} sawal: {row['question']} -> guess={guess}, asal={row['topic']}")

    accuracy = sahi / len(test_rows) * 100 if test_rows else 0
    print(f"\nAccuracy: {sahi}/{len(test_rows)} = {accuracy:.0f}%")
    print("Demo khatm. Zyada aur achha data doge to number aur badhega.")


if __name__ == "__main__":
    main()
