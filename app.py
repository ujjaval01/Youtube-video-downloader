import os
import uuid
from pathlib import Path
from flask import Flask, render_template, request, send_file, jsonify
from flask_socketio import SocketIO
import yt_dlp
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="eventlet")

DOWNLOAD_DIR = Path("downloads")
DOWNLOAD_DIR.mkdir(exist_ok=True)

def progress_hook(d):
    if d['status'] == 'downloading':
        # safer real calculation
        downloaded = d.get("downloaded_bytes", 0)
        total = d.get("total_bytes") or d.get("total_bytes_estimate", 1)
        percent_val = round(downloaded / total * 100, 1)
        socketio.emit("progress", {"progress": percent_val}, broadcast=True)

    elif d['status'] == 'finished':
        socketio.emit("progress", {"progress": 100}, broadcast=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get("url")
    quality = request.form.get("quality", "best")

    workdir = DOWNLOAD_DIR / str(uuid.uuid4())
    workdir.mkdir(parents=True, exist_ok=True)

    # quality mapping
    quality_map = {
        "1080p": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
        "720p": "bestvideo[height<=720]+bestaudio/best[height<=720]",
        "480p": "bestvideo[height<=480]+bestaudio/best[height<=480]",
        "audio": "bestaudio/best",
        "best": "bestvideo+bestaudio/best"
    }
    fmt = quality_map.get(quality, "best")

    ydl_opts = {
        "format": fmt,
        "outtmpl": str(workdir / "%(title)s.%(ext)s"),
        "progress_hooks": [progress_hook],
        "merge_output_format": "mp4",
        "quiet": True,  # console spam hatao
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = ydl.prepare_filename(info)

        # audio mp3 me rename
        if quality == "audio":
            file_path = file_path.rsplit(".", 1)[0] + ".mp3"
        elif not file_path.endswith(".mp4"):
            file_path = file_path.rsplit(".", 1)[0] + ".mp4"

    download_name = secure_filename(os.path.basename(file_path))
    return send_file(file_path, as_attachment=True, download_name=download_name)

if __name__ == '__main__':
    socketio.run(app, host="127.0.0.1", port=5000, debug=True)
