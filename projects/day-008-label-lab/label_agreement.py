"""Label Lab companion: agreement and Cohen's kappa for annotation batches.

In data labeling, raw percent agreement can flatter annotators when one
label is very common. Cohen's kappa corrects for the agreement expected
by chance, so annotation teams use it to judge whether guidelines are
clear enough and whether a batch can be trusted.

Run:  python3 label_agreement.py
"""

from collections import Counter

LABELS = ["Positive", "Neutral", "Negative"]

# A small example batch: (annotator label, gold label) per item.
BATCH = [
    ("Positive", "Positive"),
    ("Neutral", "Neutral"),
    ("Positive", "Negative"),   # sarcasm read literally
    ("Neutral", "Neutral"),
    ("Positive", "Positive"),
    ("Negative", "Negative"),
    ("Positive", "Neutral"),    # evenly mixed message
    ("Positive", "Positive"),
    ("Negative", "Negative"),
    ("Neutral", "Neutral"),
    ("Positive", "Positive"),
    ("Negative", "Negative"),
]


def agreement(pairs):
    """Fraction of items where the annotator matched the gold label."""
    return sum(1 for picked, gold in pairs if picked == gold) / len(pairs)


def cohens_kappa(pairs, labels=LABELS):
    """Cohen's kappa: agreement corrected for chance."""
    n = len(pairs)
    observed = agreement(pairs)
    picked_counts = Counter(picked for picked, _ in pairs)
    gold_counts = Counter(gold for _, gold in pairs)
    expected = sum(
        (picked_counts[label] / n) * (gold_counts[label] / n) for label in labels
    )
    if expected == 1:
        return 1.0
    return (observed - expected) / (1 - expected)


def confusion(pairs, labels=LABELS):
    """Print a gold-vs-annotator confusion table."""
    print("gold \\ picked | " + " | ".join(f"{label:>8}" for label in labels))
    for gold in labels:
        row = [sum(1 for p, g in pairs if g == gold and p == label) for label in labels]
        print(f"{gold:>13} | " + " | ".join(f"{count:>8}" for count in row))


if __name__ == "__main__":
    print(f"Items labeled : {len(BATCH)}")
    print(f"Agreement     : {agreement(BATCH):.1%}")
    print(f"Cohen's kappa : {cohens_kappa(BATCH):.2f}")
    print()
    confusion(BATCH)
