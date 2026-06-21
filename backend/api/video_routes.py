from flask import Blueprint, request, jsonify
import cv2
import numpy as np
from ..modules.vision_analysis.eye_contact import EyeContactDetector
from ..modules.vision_analysis.emotion_detection import EmotionDetector
from ..modules.fusion_engine import FusionEngine

video_bp = Blueprint("video", __name__)

eye_detector = EyeContactDetector()
emotion_detector = EmotionDetector()
fusion_engine = FusionEngine()

def to_python_types(obj):
    if isinstance(obj, dict):
        return {k: to_python_types(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [to_python_types(v) for v in obj]
    elif isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    elif isinstance(obj, (np.integer,)):
        return int(obj)
    elif isinstance(obj, (np.floating,)):
        return float(obj)
    return obj

@video_bp.route("/analyze", methods=["POST"])
def analyze_frame():
    if "frame" not in request.files:
        return jsonify({"error": "No frame uploaded"}), 400

    file = request.files["frame"]
    npimg = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

    if frame is None:
        return jsonify({"error": "Invalid frame"}), 400

    eye_result = eye_detector.estimate_eye_contact(frame)
    emotion_result = emotion_detector.detect_emotion(frame)

    vision_fusion = fusion_engine.fuse_vision(
        eye_result=eye_result,
        emotion_result=emotion_result
    )

    return jsonify(
        to_python_types({
            "eye_contact": eye_result,
            "emotion": emotion_result,
            "vision_fusion": vision_fusion
        })
    )
