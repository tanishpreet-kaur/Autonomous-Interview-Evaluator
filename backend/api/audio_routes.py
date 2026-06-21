import os
import uuid
import subprocess
import whisper
from flask import Blueprint, request, jsonify

audio_bp = Blueprint("audio", __name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
TEMP_DIR = os.path.join(BASE_DIR, "..", "..", "temp")
os.makedirs(TEMP_DIR, exist_ok=True)

FFMPEG_PATH = r"C:\ffmpeg\bin\ffmpeg.exe"

model = whisper.load_model("base")

@audio_bp.route("/upload", methods=["POST"])
def upload_audio():
    if "audio" not in request.files:
        return jsonify({"error": "No audio file"}), 400

    audio_file = request.files["audio"]
    uid = str(uuid.uuid4())

    webm_path = os.path.join(TEMP_DIR, f"{uid}.webm")
    wav_path = os.path.join(TEMP_DIR, f"{uid}.wav")

    audio_file.save(webm_path)

    if os.path.getsize(webm_path) < 5000:
        os.remove(webm_path)
        return jsonify({"transcript": ""})

    try:
        subprocess.run(
            [
                FFMPEG_PATH,
                "-y",
                "-i", webm_path,
                "-ar", "16000",
                "-ac", "1",
                wav_path
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            check=True
        )
    except subprocess.CalledProcessError as e:
        return jsonify({"error": "FFmpeg failed"}), 500

    result = model.transcribe(wav_path)
    transcript = result.get("text", "").strip()

    for f in (webm_path, wav_path):
        try:
            os.remove(f)
        except:
            pass

    if not transcript or len(transcript) < 3:
        return jsonify({"transcript": ""})

    return jsonify({"transcript": transcript})
