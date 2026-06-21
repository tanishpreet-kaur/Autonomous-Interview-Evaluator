from flask import Blueprint, request, jsonify, render_template
import json
from ..modules.interview_engine.question_selector import QuestionSelector, QUESTION_FILE

interview_bp = Blueprint("interview", __name__)
selector = QuestionSelector()

@interview_bp.route("/")
def interview_page():
    return render_template("interview.html")

@interview_bp.route("/start", methods=["POST", "GET"])
def start_interview():
    try:
        with open(QUESTION_FILE, "r") as f:
            questions = json.load(f)
    except FileNotFoundError:
        return jsonify({"status": "error", "message": "Question file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"status": "error", "message": "Invalid JSON"}), 500

    return jsonify({
        "status": "success",
        "questions": [q["question"] for q in questions]
    })

@interview_bp.route("/next", methods=["POST"])
def next_question():
    data = request.json or {}
    previous_score = data.get("previous_score", 0)
    asked_ids = data.get("asked_ids", [])
    next_q = selector.select_next(previous_score=previous_score, asked_ids=asked_ids)
    if not next_q:
        return jsonify({"message": "Interview completed"})
    asked_ids.append(next_q["id"])
    return jsonify({
        "question_id": next_q["id"],
        "question": next_q["question"],
        "asked_ids": asked_ids
    })
