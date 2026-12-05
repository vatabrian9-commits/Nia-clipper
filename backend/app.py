
import os
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "/tmp/nia_uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 500 * 1024 * 1024

ALLOWED_EXTENSIONS = {"mp4", "mov", "mkv", "webm"}

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Nia Clipping!"
    })

@app.route("/health")
def health():
    return jsonify({"status": "running"})

@app.route("/upload", methods=["POST"])
def upload_video():
    if "video" not in request.files:
        return jsonify({"error": "No video selected"}), 400

    video = request.files["video"]

    if not video.filename:
        return jsonify({"error": "Empty filename"}), 400

    filename = secure_filename(video.filename)
    extension = filename.rsplit(".", 1)[-1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Unsupported video format"}), 400

    video.save(os.path.join(UPLOAD_FOLDER, filename))

    return jsonify({
        "message": "Video uploaded successfully",
        "filename": filename
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
