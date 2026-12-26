from flask import Flask, render_template, request, send_from_directory, flash, redirect, url_for
from yt_dlp import YoutubeDL
from urllib.parse import urlparse
from pathlib import Path
import uuid
import os

app = Flask(__name__)
app.secret_key = os.environ.get("VIDEX_SECRET", "videx-secret-2026")

DOWNLOAD_DIR = Path(__file__).parent / "downloads"
DOWNLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_HOSTS = (
    "instagram.com", "tiktok.com", "youtube.com", "youtu.be"
)

def valid_url(value):
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower()
        return parsed.scheme == "https" and any(
            host == d or host.endswith("." + d)
            for d in ALLOWED_HOSTS
        )
    except Exception:
        return False

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")

    url = request.form.get("url", "").strip()

    if not valid_url(url):
        flash("Instagram, TikTok yoki YouTube havolasini kiriting.")
        return redirect(url_for("index"))

    file_id = uuid.uuid4().hex
    output = str(DOWNLOAD_DIR / (file_id + ".%(ext)s"))

    options = {
        "format": "best",
        "outtmpl": output,
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "socket_timeout": 30,
        "max_filesize": 250 * 1024 * 1024,
        "retries": 3,
    }

    try:
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            actual = Path(filename)

            if not actual.exists():
                candidates = list(DOWNLOAD_DIR.glob(file_id + ".*"))
                if not candidates:
                    raise RuntimeError("Video fayli topilmadi.")
                actual = candidates[0]

        return render_template(
            "done.html",
            filename=actual.name,
            title=info.get("title", "Video")
        )

    except Exception as e:
        print("VIDEX XATOSI:", repr(e))
        flash("Video yuklanmadi. Havolani tekshiring.")
        return redirect(url_for("index"))

@app.route("/file/<path:filename>")
def get_file(filename):
    if Path(filename).name != filename:
        return "Not found", 404

    file_path = DOWNLOAD_DIR / filename

    if not file_path.is_file():
        return "Not found", 404

    return send_from_directory(
        DOWNLOAD_DIR,
        filename,
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
