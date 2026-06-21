import cv2

class EmotionDetector:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        )
        self.mouth_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_smile.xml"
        )

    def detect_emotion(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            return {
                "emotion": "No Face",
                "confidence": 0.0
            }

        x, y, w, h = faces[0]
        face_roi = gray[y:y+h, x:x+w]

        mouths = self.mouth_cascade.detectMultiScale(
            face_roi, scaleFactor=1.7, minNeighbors=20
        )

        if len(mouths) == 0:
            return {
                "emotion": "Neutral",
                "confidence": 0.4
            }

        mx, my, mw, mh = mouths[0]
        openness_ratio = mh / h

        if openness_ratio > 0.35:
            emotion = "Confident"
        elif openness_ratio < 0.20:
            emotion = "Nervous"
        else:
            emotion = "Neutral"

        confidence = min(1.0, openness_ratio * 2)

        return {
            "emotion": emotion,
            "confidence": round(confidence, 2)
        }
