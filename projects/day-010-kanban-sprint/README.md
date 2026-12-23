# Day 010 — Kanban Sprint 🏃

An 8-day sprint on a Kanban board, simulated entirely in the browser.
Pull work, respect the limits, clear the blockers, and ship as much value
as you can before the sprint clock runs out.

**Skill it demonstrates:** Project management — Kanban flow, WIP limits,
burndown tracking, blocker escalation, and scope-change handling.

## How it works

- **The board:** Backlog → Doing → Review → Done, with ten tasks that each
  carry a value (what shipping it is worth) and an effort (days of work).
- **WIP limits:** Doing holds at most 3 tasks and Review at most 2. Try to
  start a fourth task and the board refuses — finish something first.
  *Stop starting, start finishing.*
- **The sprint clock:** each **Work one day** press adds progress to every
  unblocked Doing card and reviews everything in Review. Finished cards
  move to Review, reviewed cards ship to Done.
- **Blockers:** on days 3 and 6 a Doing card gets stuck on an external
  dependency and stops progressing until you unblock it — while still
  eating a WIP slot.
- **Scope change:** on day 4 an urgent checkout fix lands in the Backlog.
  Taking it means something else slips; the burndown jumps to show it.
- **Burndown chart:** remaining effort vs the ideal line, updated daily.
- **End-of-sprint summary:** tasks shipped, value delivered, flow
  warnings, blocked days, and a grade — plus what was left unfinished.
- **Controls:** drag and drop, tap-to-select then tap a column (phone
  friendly), or the buttons on each card. Dark/light toggle, responsive
  glass/gradient design, one self-contained HTML file, no external assets.

## Companion file

[`kanban_sprint.py`](kanban_sprint.py) models the same board rules in
Python — WIP-limit checks, a day of work, and the burndown series — and
plays a scripted sprint when run directly:

```bash
python3 kanban_sprint.py
```

## Contact

- 📧 Email: [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com)
- 🐦 Twitter/X: [@vinchixx](https://x.com/vinchixx)

---

Built by **David Oyedeji** · 📧 [Davidoyedeji2@gmail.com](mailto:Davidoyedeji2@gmail.com) · 🐦 [@vinchixx](https://x.com/vinchixx)
