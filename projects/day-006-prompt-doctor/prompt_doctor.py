#!/usr/bin/env python3
"""Prompt Doctor — a tiny prompt-engineering checklist scorer.

Paste in a prompt and it checks for the ingredients from the game:
a clear task, audience, output format, constraints, an example,
and grounding. Run:  python3 prompt_doctor.py "your prompt here"
With no argument it scores a weak and a strong example instead.
"""

import re
import sys

CHECKS = [
    ("Clear task verb", r"\b(write|explain|summarize|list|classify|translate|describe|give|create)\b",
     "Start with a clear task verb: write, explain, list..."),
    ("Audience named", r"\b(for|audience|beginner|expert|child|student|manager|owner)s?\b",
     "Say who the answer is for."),
    ("Output format", r"\b(bullet|table|list|paragraph|json|words|sentences|format|exactly \d)\b",
     "Specify the shape: bullets, a table, a word count..."),
    ("Constraints", r"\b(under|only|exactly|no more|at most|do not|don't|avoid|without)\b",
     "Add limits: length, exclusions, things to avoid."),
    ("Example given", r"\b(example|e\.g\.|for instance|→|->)\b",
     "Show one example of the output you want (few-shot)."),
    ("Tone or role", r"\b(tone|friendly|formal|act as|you are|coach|teacher)\b",
     "Set a tone or a role for the model."),
]


def diagnose(prompt: str) -> int:
    """Print a checklist diagnosis; return the score out of len(CHECKS)."""
    print(f'\nPrompt: "{prompt}"')
    score = 0
    for name, pattern, tip in CHECKS:
        ok = bool(re.search(pattern, prompt, re.IGNORECASE))
        score += ok
        print(f"  {'✅' if ok else '❌'} {name}" + ("" if ok else f" — {tip}"))
    print(f"  Score: {score}/{len(CHECKS)}",
          "— healthy prompt! 🩺" if score >= 5 else "— needs treatment. 💊")
    return score


if __name__ == "__main__":
    if len(sys.argv) > 1:
        diagnose(" ".join(sys.argv[1:]))
    else:
        diagnose("Write something about dogs.")
        diagnose(
            "Write a 100-word intro about why border collies need daily "
            "exercise, for first-time dog owners, in a friendly tone. "
            "Use exactly 3 short paragraphs and do not mention breeds "
            "other than border collies."
        )
