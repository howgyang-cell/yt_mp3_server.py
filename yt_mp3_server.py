from flask import Flask, request, render_template_string, send_file
import yt_dlp
import os

app = Flask(__name__)

HTML = """
<!doctype html>
<title>YouTube to MP3</title>
<h2>YouTube to MP3 Downloader</h2>
<form method="post">
  <input type="text" name="url" placeholder="Paste YouTube URL" size="60" required>
  <br><br>
  <button type="submit">Download MP3</button>
</form>
<p>{{ message }}</p>
"""

TEMP_FOLDER = os.path.join(os.getcwd(), "temp")
os.makedirs(TEMP_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        url = request.form["url"]

        ydl_opts = {
            'format': 'bestaudio',
            'outtmpl': os.path.join(TEMP_FOLDER, '%(title)s.%(ext)s'),
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'noplaylist': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            mp3_file = os.path.splitext(filename)[0] + ".mp3"

        return send_file(mp3_file, as_attachment=True)

    return render_template_string(HTML, message="")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
