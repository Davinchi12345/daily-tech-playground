"""Anatomy Arcade — terminal edition.

Match each body function to the organ or system doing the job.
Run:  python anatomy_quiz.py
"""

import random

QUESTIONS = [
    ("Pumps oxygen-rich blood out to the whole body through the aorta.",
     "Heart", "The left ventricle pushes blood into the aorta."),
    ("Tiny air sacs where oxygen enters the blood and carbon dioxide leaves.",
     "Alveoli", "Alveoli give the lungs a huge surface area for gas exchange."),
    ("Filters blood, makes bile, and stores glycogen for energy.",
     "Liver", "The liver is the body's chemical plant: detox, bile, energy."),
    ("Filters waste from blood and balances water and salts to make urine.",
     "Kidneys", "Each kidney holds about a million nephrons that filter blood."),
    ("Produces insulin and digestive enzymes.",
     "Pancreas", "The pancreas is both endocrine (insulin) and exocrine (enzymes)."),
    ("Coordinates balance and fine, smooth movement.",
     "Cerebellum", "The cerebellum fine-tunes movement like a choreographer."),
    ("Absorbs most nutrients from digested food through tiny villi.",
     "Small intestine", "Villi multiply the small intestine's absorbing surface."),
    ("The dome-shaped muscle that powers breathing.",
     "Diaphragm", "When it contracts and flattens, air rushes into the lungs."),
]


def main() -> None:
    questions = QUESTIONS[:]
    random.shuffle(questions)
    score = 0
    print("Anatomy Arcade — type the organ or system for each clue.\n")
    for clue, answer, why in questions:
        guess = input(f"{clue}\n> ").strip()
        if guess.lower() == answer.lower():
            score += 1
            print(f"Correct! {why}\n")
        else:
            print(f"Not quite — it's the {answer}. {why}\n")
    print(f"Final score: {score}/{len(questions)}")


if __name__ == "__main__":
    main()
