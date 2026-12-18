"""Rubric Rush companion: grade AI answers against rubric criteria.

Each criterion is a small check function. An answer passes only when every
criterion holds — the same all-must-pass rule the game teaches.
"""

import re


def one_sentence(text):
    return len([s for s in re.split(r"[.!?]+", text) if s.strip()]) == 1


def contains(*words):
    return lambda text: all(w.lower() in text.lower() for w in words)


def excludes(word):
    return lambda text: word.lower() not in text.lower()


CASES = [
    {
        "prompt": "Summarise photosynthesis in exactly one sentence.",
        "answer": "Plants use sunlight, water and air to make food and release oxygen.",
        "rubric": {
            "accuracy: mentions sunlight": contains("sunlight"),
            "instruction: exactly one sentence": one_sentence,
        },
    },
    {
        "prompt": "Slogan for a coffee shop, without the word 'coffee'.",
        "answer": "Start your morning with the best coffee in town!",
        "rubric": {
            "instruction: no banned word": excludes("coffee"),
            "instruction: exactly one sentence": one_sentence,
        },
    },
    {
        "prompt": "Translate 'thank you' into French and Spanish.",
        "answer": "French: merci. Spanish: gracias.",
        "rubric": {
            "completeness: French included": contains("merci"),
            "completeness: Spanish included": contains("gracias"),
        },
    },
]


def grade(case):
    results = {name: check(case["answer"]) for name, check in case["rubric"].items()}
    return all(results.values()), results


if __name__ == "__main__":
    for case in CASES:
        passed, results = grade(case)
        print(f"{'PASS' if passed else 'FAIL'}  {case['prompt']}")
        for name, ok in results.items():
            print(f"  {'✓' if ok else '✗'} {name}")
