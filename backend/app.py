from flask import Flask, render_template
import os
from .config import Config
from .api.interview_routes import interview_bp
from .api.audio_routes import audio_bp
from .api.video_routes import video_bp
from .api.feedback_routes import feedback_bp


def create_app():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    TEMPLATE_DIR = os.path.join(BASE_DIR, "../frontend/templates")
    STATIC_DIR = os.path.join(BASE_DIR, "../frontend/static")

    app = Flask(
        __name__,
        template_folder=TEMPLATE_DIR,
        static_folder=STATIC_DIR
    )

    app.config.from_object(Config)

    os.makedirs(app.config["AUDIO_UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["VIDEO_UPLOAD_FOLDER"], exist_ok=True)

    # blueprints
    app.register_blueprint(interview_bp, url_prefix="/interview")
    app.register_blueprint(audio_bp, url_prefix="/audio")
    app.register_blueprint(video_bp, url_prefix="/video")
    app.register_blueprint(feedback_bp, url_prefix="/feedback")

    @app.route("/")
    def home():
        return render_template("index.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=Config.DEBUG
    )
