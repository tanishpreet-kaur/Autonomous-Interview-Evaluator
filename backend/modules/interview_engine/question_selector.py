import json
import os
import random

QUESTION_FILE = os.path.join(
    os.path.dirname(__file__),
    "question_bank.json"
)

class QuestionSelector:
    def __init__(self):
        with open(QUESTION_FILE, "r") as f:
            self.questions = json.load(f)

    def select_next(self, previous_score=None, asked_ids=None):
        if asked_ids is None:
            asked_ids = []
        remaining = [q for q in self.questions if q["id"] not in asked_ids]

        if not remaining:
            return None

        if previous_score is None:
            return remaining[0]

        if previous_score >= 0.75:
            difficulty = "hard"
        elif previous_score >= 0.5:
            difficulty = "medium"
        else:
            difficulty = "easy"

        filtered = [q for q in remaining if q["difficulty"] == difficulty]

        return random.choice(filtered) if filtered else random.choice(remaining)
