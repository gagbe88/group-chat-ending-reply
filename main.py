#!/usr/bin/env python3
"""Write the one reply that ends a heated group chat argument to entry.txt."""

from pathlib import Path

MAX_WORDS = 25
MAX_CHARS = 280

CANDIDATES = [
    {
        "text": "Official ruling: this argument is adjourned until everyone has had a nap and a snack. Bring receipts and hummus. Court is closed.",
        "funny": 5,
        "relatable": 5,
        "original": 4,
    },
    {
        "text": "New rule: the next person to reply buys coffee for the group. I have spoken. Meeting adjourned.",
        "funny": 4,
        "relatable": 5,
        "original": 3,
    },
    {
        "text": "I have read both essays. No points awarded. Snack break in five, bring chips or bring silence.",
        "funny": 4,
        "relatable": 4,
        "original": 4,
    },
    {
        "text": "Both of you are right and the real villain is whoever booked the early meeting. Case closed.",
        "funny": 4,
        "relatable": 5,
        "original": 3,
    },
    {
        "text": "This argument is now closed for maintenance. Please enjoy this photo of my cat and reconvene tomorrow.",
        "funny": 4,
        "relatable": 3,
        "original": 4,
    },
    {
        "text": "Ruling from the court of the group chat: everyone is tired, nobody is wrong, hummus for all.",
        "funny": 4,
        "relatable": 3,
        "original": 4,
    },
]


def fits(text):
    return len(text.split()) <= MAX_WORDS and len(text) <= MAX_CHARS


def pick(candidates):
    usable = [c for c in candidates if fits(c["text"])]
    if not usable:
        raise SystemExit("no candidate fits the limits")
    return max(usable, key=lambda c: (c["funny"] + c["relatable"] + c["original"], -len(c["text"])))


def write_entry(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main():
    entry = pick(CANDIDATES)["text"]
    path = write_entry(entry)
    print(entry)
    print(f"words={len(entry.split())} chars={len(entry)} written={path}")


if __name__ == "__main__":
    main()
