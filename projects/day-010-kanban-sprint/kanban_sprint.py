"""Kanban Sprint - the board rules from the web game, modelled in Python.

Skill demonstrated: project management (Kanban flow, WIP limits, burndown).
Run directly to play a scripted 8-day sprint and print its burndown.
"""

from dataclasses import dataclass, field

WIP_LIMITS = {"doing": 3, "review": 2}
SPRINT_DAYS = 8


@dataclass
class Task:
    title: str
    value: int
    effort: int
    progress: int = 0
    column: str = "backlog"
    blocked: bool = False
    reviewed: bool = False


@dataclass
class Board:
    tasks: list = field(default_factory=list)
    day: int = 1
    burndown: list = field(default_factory=list)

    def in_column(self, column):
        return [t for t in self.tasks if t.column == column]

    def remaining_effort(self):
        return sum(
            0 if t.column == "done" else t.effort - min(t.progress, t.effort)
            for t in self.tasks
        )

    def shipped_value(self):
        return sum(t.value for t in self.in_column("done"))

    def move(self, task, target):
        """Move a task if flow rules allow it; return (ok, reason)."""
        if target == "doing" and task.column == "backlog":
            if len(self.in_column("doing")) >= WIP_LIMITS["doing"]:
                return False, "WIP limit: Doing is full - finish before starting."
        elif target == "review":
            if task.column != "doing" or task.progress < task.effort or task.blocked:
                return False, "Only finished, unblocked Doing work enters Review."
            if len(self.in_column("review")) >= WIP_LIMITS["review"]:
                return False, "WIP limit: Review is full - ship something first."
        elif target == "done":
            if task.column != "review" or not task.reviewed:
                return False, "Work must spend a day in Review before shipping."
        elif target not in ("backlog", "doing"):
            return False, f"Cannot move {task.column} -> {target}."
        task.column = target
        if target == "review":
            task.reviewed = False
        return True, "ok"

    def work_one_day(self):
        for task in self.in_column("doing"):
            if not task.blocked and task.progress < task.effort:
                task.progress += 1
        for task in self.in_column("review"):
            task.reviewed = True
        self.burndown.append((self.day, self.remaining_effort()))
        self.day += 1


def demo():
    board = Board(tasks=[
        Task("Fix login bug", 9, 2), Task("Payment retry flow", 10, 3),
        Task("Landing page hero", 8, 2), Task("Search filters", 7, 2),
        Task("Analytics chart", 7, 2), Task("Export to CSV", 6, 2),
        Task("Email template", 5, 1), Task("Dark mode toggle", 5, 2),
        Task("Profile avatar upload", 4, 1), Task("Onboarding tour", 8, 3),
    ])
    print(f"Sprint start: {len(board.tasks)} tasks, "
          f"{board.remaining_effort()} effort, {SPRINT_DAYS} days\n")
    for _ in range(SPRINT_DAYS):
        # Ship reviewed work, send finished work to review, pull new work.
        for task in list(board.in_column("review")):
            board.move(task, "done")
        for task in list(board.in_column("doing")):
            board.move(task, "review")
        backlog = sorted(board.in_column("backlog"),
                         key=lambda t: t.value / t.effort, reverse=True)
        for task in backlog:
            board.move(task, "doing")
        board.work_one_day()
        print(f"Day {board.burndown[-1][0]}: remaining effort "
              f"{board.burndown[-1][1]}, shipped value {board.shipped_value()}")
    for task in list(board.in_column("review")):
        board.move(task, "done")
    done = len(board.in_column("done"))
    print(f"\nSprint over: {done}/{len(board.tasks)} tasks shipped, "
          f"value {board.shipped_value()}.")
    print("Burndown (day, remaining):", board.burndown)


if __name__ == "__main__":
    demo()
