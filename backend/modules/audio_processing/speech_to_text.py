import whisper
import speech_recognition as sr
import os

class SpeechToText:
    def __init__(self, model_size="base"):
        try:
            self.whisper_model = whisper.load_model(model_size)
            self.use_whisper = True
        except Exception:
            self.use_whisper = False
            self.recognizer = sr.Recognizer()

    def transcribe(self, audio_path):
        if not os.path.exists(audio_path):
            return ""

        if self.use_whisper:
            try:
                result = self.whisper_model.transcribe(audio_path)
                return result.get("text", "").strip()
            except Exception:
                pass

        try:
            with sr.AudioFile(audio_path) as source:
                audio = self.recognizer.record(source)
                return self.recognizer.recognize_google(audio)
        except Exception:
            return ""
