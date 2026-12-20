# Day 007 — Token Trail 🛤️

Language models don't read words — they read tokens: chunks of text, often
smaller than a word. Type anything and watch it split into token chips,
check the characters-per-token ratio, and see how much of a 200-token
context-window budget your text eats. Presets show why rare words, long
numbers, code, and emoji cost more tokens than plain English, and a
six-phrase quiz tests whether you can guess the count before the split
is revealed.

**Skill demonstrated:** NLP — tokenization, subword splitting, context
windows, and why token count drives cost and limits.

**Play it:** open `index.html` in a browser, or play it live:
<https://davinchi12345.github.io/daily-tech-playground/projects/day-007-token-trail/>

**Companion file:** [`tokenizer.py`](tokenizer.py) is the same simplified
rule-based tokenizer in Python — run it and type a sentence to see the
split and the count. Real models learn their chunks from data
(byte-pair encoding), so exact splits differ; the pattern is the same.

---

Built by **David Oyedeji** · 📧 [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com) · 🐦 [@vinchixx](https://x.com/vinchixx)
