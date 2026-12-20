"""Token Trail companion: a simplified, rule-based tokenizer.

Real language models learn their token chunks from data (byte-pair
encoding), so their exact splits differ. This toy version teaches the
same pattern: common short words stay whole, long or rare words split
into subwords, digits group in threes, punctuation stands alone, and a
leading space rides along with the next token.

Run:  python3 tokenizer.py "Tokenization is unintuitive!"
"""

import re
import sys

COMMON = set(
    "the of and a an to in is it you that he was for on are as with his "
    "they i at be this have from or one had by word but not what all were "
    "we when your can said there use each which she do how their if will "
    "token tokens text model data word words language prompt answer".split()
)

SUFFIXES = [
    "ization", "isation", "ingly", "edly", "ing", "tion", "sion",
    "ness", "ment", "able", "ible", "ally", "ful", "less", "ers",
    "est", "ed", "er", "ly", "es", "s",
]


def split_word(word):
    lower = word.lower()
    if len(word) <= 4 or lower in COMMON:
        return [word]
    stem, suffix = word, ""
    for suf in SUFFIXES:
        if lower.endswith(suf) and len(word) - len(suf) >= 3:
            stem, suffix = word[: -len(suf)], word[-len(suf):]
            break
    parts, i = [], 0
    while len(stem) - i > 4:
        n = 3 if len(stem) - i == 5 else 4
        parts.append(stem[i:i + n])
        i += n
    if i < len(stem):
        parts.append(stem[i:])
    if suffix:
        parts.append(suffix)
    return parts


def tokenize(text):
    tokens = []
    for chunk in re.findall(r" ?[A-Za-z]+(?:'[A-Za-z]+)?| ?\d+| ?[^\sA-Za-z\d]|\s+", text):
        if chunk.isspace():
            tokens.append(chunk)
            continue
        lead = " " if chunk.startswith(" ") else ""
        body = chunk[len(lead):]
        if body.isdigit():
            pieces = [body[i:i + 3] for i in range(0, len(body), 3)]
        elif body[0].isalpha():
            pieces = split_word(body)
        else:
            pieces = [body]
        tokens.extend(lead + p if idx == 0 else p for idx, p in enumerate(pieces))
    return tokens


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or input("Type a sentence: ")
    result = tokenize(text)
    print(" | ".join(t.replace(" ", "␣") for t in result))
    print(f"{len(result)} tokens, {len(text)} characters, "
          f"{len(text) / max(len(result), 1):.1f} chars/token")
