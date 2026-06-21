import cv2

class EyeContactDetector:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_eye.xml")

    def estimate_eye_contact(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        if len(faces) == 0:
            return {
                "eye_contact_score": 0.0, "looking_at_camera": False
            }
        x, y, w, h = faces[0]
        face_roi = gray[y:y+h, x:x+w]
        eyes = self.eye_cascade.detectMultiScale(face_roi, 1.3, 5)
        if len(eyes) < 2:
            return {
                "eye_contact_score": 0.2, "looking_at_camera": False
            }
        eye_centers = []
        for (ex, ey, ew, eh) in eyes[:2]:
            cx = ex + ew / 2
            eye_centers.append(cx)
        avg_eye_x = sum(eye_centers) / len(eye_centers)
        face_center_x = w / 2
        deviation = abs(avg_eye_x - face_center_x) / face_center_x
        score = max(0.0, 1 - deviation)

        return {
            "eye_contact_score": round(score, 2),
            "looking_at_camera": score > 0.6
        }
