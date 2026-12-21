# Day 008 — Label Lab 🏷️

An annotation-studio game: twelve short messages wait in a labeling queue,
and you label each one **Positive**, **Neutral**, or **Negative** by following
a visible guideline panel — dominant feeling wins, sarcasm counts by intent,
and evenly mixed messages are Neutral.

**Skill it demonstrates:** data labeling & annotation — guideline
interpretation, gold labels, edge-case flagging, and inter-annotator
agreement.

## How it works

- **Guideline panel** stays on screen, just like a real labeling task, with
  a queue tracker showing every item's status.
- Pick a label by clicking or with keyboard shortcuts (`1` / `2` / `3`),
  set a **confidence slider**, and 🚩 flag **edge cases** (sarcasm, mixed
  feelings, ambiguity) before submitting with `Enter`.
- **Live scoring:** progress bar, percent agreement with the gold labels,
  **Cohen's kappa** (agreement corrected for chance), streak, and flag count.
- Instant animated feedback explains the gold label and whether your
  edge-case flag matched the gold set.
- A **results dashboard** shows a confusion-style breakdown (gold vs your
  picks), confidence calibration (confidence when right vs wrong), and
  edge-case flag accuracy — then replay with a shuffled queue.
- Dark/light toggle, responsive layout, one self-contained HTML file with
  no external assets.

## Companion file

[`label_agreement.py`](label_agreement.py) computes percent agreement,
Cohen's kappa, and a confusion table for a small example annotation batch
in pure Python:

```bash
python3 label_agreement.py
```

## Contact

- 📧 Email: [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com)
- 🐦 Twitter/X: [@vinchixx](https://x.com/vinchixx)

---

Built by **David Oyedeji** · 📧 [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com) · 🐦 [@vinchixx](https://x.com/vinchixx)
