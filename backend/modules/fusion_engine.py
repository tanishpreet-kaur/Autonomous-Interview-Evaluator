class FusionEngine:
    def __init__(self, max_history=30):
        self.eye_scores = []
        self.emotion_scores = []
        self.max_history = max_history  

    def _rolling_average(self, values):
        return sum(values) / len(values) if values else 0.0

    # Vision Fusion
    def fuse_vision(self, eye_result, emotion_result):
        eye = float(eye_result.get("eye_contact_score", 0.5))
        emotion = float(emotion_result.get("confidence", 0.5))
        self.eye_scores.append(eye)
        self.emotion_scores.append(emotion)
        self.eye_scores = self.eye_scores[-self.max_history:]
        self.emotion_scores = self.emotion_scores[-self.max_history:]
        avg_eye = self._rolling_average(self.eye_scores)
        avg_emotion = self._rolling_average(self.emotion_scores)
        non_verbal_score = max(0.4, (0.6 * avg_eye + 0.4 * avg_emotion))
        return {
            "non_verbal_score": round(non_verbal_score, 2),
            "details": {
                "avg_eye_contact": round(avg_eye, 2),
                "avg_emotion_confidence": round(avg_emotion, 2)
            }
        }

    # Multimodal Fusion
    def fuse_all(self, nlp_scores, vision_score, audio_scores=None):
        relevance = nlp_scores.get("relevance", 0.3)
        grammar = nlp_scores.get("grammar", 0.5)
        vocabulary = nlp_scores.get("vocabulary", 0.5)
        fluency = audio_scores.get("fluency", 0.6) if audio_scores else 0.6
        verbal_score = (
            0.4 * relevance +
            0.25 * grammar +
            0.2 * vocabulary +
            0.15 * fluency
        )
        verbal_score = max(0.4, verbal_score)
        confidence_score = (
            0.6 * verbal_score +
            0.4 * vision_score
        )
        return {
            "verbal_score": round(verbal_score, 2),
            "non_verbal_score": round(vision_score, 2),
            "confidence_score": round(confidence_score, 2),
            "presence": self._presence_label(confidence_score)
        }

    def _presence_label(self, score):
        if score >= 0.8:
            return "Excellent"
        elif score >= 0.65:
            return "Good"
        elif score >= 0.5:
            return "Average"
        else:
            return "Needs Improvement"
