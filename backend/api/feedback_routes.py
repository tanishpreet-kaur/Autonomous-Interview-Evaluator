from flask import Blueprint, request, jsonify, render_template, session
import json
import logging
from ..modules.fusion_engine import FusionEngine
from ..modules.report_builder import build_report
from ..modules.nlp_analysis import NLPAnalyzer
from ..modules.audio_processing.speech_to_text import SpeechToText

logging.basicConfig(level=logging.INFO)
feedback_bp = Blueprint("feedback", __name__)

nlp_analyzer = NLPAnalyzer()
fusion_engine = FusionEngine()
stt = SpeechToText()

@feedback_bp.route("/evaluate", methods=["POST"])
def evaluate_answer():
    data = request.json or {}

    if "body" in data:
        try:
            data = json.loads(data["body"])
        except json.JSONDecodeError:
            logging.error("Failed to parse nested JSON in 'body'")
            return jsonify({"error": "Invalid JSON format"}), 400

    logging.info(f"Processed data: {data}")

    question = data.get("question", "").strip()
    transcript = data.get("transcript", "").strip()
    vision_scores = data.get("vision_scores", {})

    if not transcript:
        logging.error("Empty transcript received")
        return jsonify({"error": "Empty transcript received"}), 400

    if not question:
        logging.error("Question not provided")
        return jsonify({"error": "Question not provided"}), 400
    
    
    logging.info(f"Question: {question}")
    logging.info(f"Transcript: {transcript}")
    logging.info(f"Vision scores: {vision_scores}")

    # NLP analysis
    nlp_scores = nlp_analyzer.analyze(question, transcript)
    logging.info(f"NLP scores: {nlp_scores}")

    # Vision fusion
    eye_result = vision_scores.get("eye", {})
    emotion_result = vision_scores.get("emotion", {})
    vision_result = fusion_engine.fuse_vision(eye_result=eye_result, emotion_result=emotion_result)
    logging.info(f"Vision fusion result: {vision_result}")

    # Multimodal fusion
    scores = fusion_engine.fuse_all(nlp_scores=nlp_scores, vision_score=vision_result.get("non_verbal_score", 0))
    logging.info(f"Final fused scores: {scores}")

    session.setdefault("scores", []).append(scores)

    return jsonify({
        "final_score": scores.get("confidence_score", 0),
        "scores": scores
    })
