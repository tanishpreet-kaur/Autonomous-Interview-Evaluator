import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    DEBUG = True
    SECRET_KEY = "dev-secret-key"  
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    AUDIO_UPLOAD_FOLDER = os.path.join(UPLOAD_FOLDER, "audio")
    VIDEO_UPLOAD_FOLDER = os.path.join(UPLOAD_FOLDER, "video")
    ALLOWED_AUDIO_EXTENSIONS = {"wav", "mp3", "m4a"}
    ALLOWED_VIDEO_EXTENSIONS = {"mp4", "mov", "avi"}
