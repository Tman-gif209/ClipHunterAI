import base64
import os
import tempfile
import uuid
import yt_dlp
import traceback

# Use system temp directory (e.g., /tmp on Linux/serverless) or local folder
DOWNLOAD_FOLDER = os.path.join(tempfile.gettempdir(), "downloads")
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def get_cookie_file():
    cookie_text = os.environ.get("YOUTUBE_COOKIES")

    if not cookie_text:
        print("No cookie env found")
        return None

    cookie_path = os.path.join(
        tempfile.gettempdir(),
        "yt_cookies.txt"
    )

    with open(cookie_path, "w", encoding="utf-8") as f:
        f.write(cookie_text)

    print("Cookie file written:", cookie_path)

    return cookie_path

def download_video(url: str) -> str:
    unique_id = str(uuid.uuid4())
    output_template = os.path.join(DOWNLOAD_FOLDER, f"{unique_id}.%(ext)s")

    ydl_opts = {
    "format": "best",
    "outtmpl": output_template,
    "quiet": False,
    "noplaylist": True,
    "retries": 10,
    "extractor_args": {
        "youtube": {
            "player_client": ["web"]
        }
    }
}
    ydl.extract_info(url, download=False)
    
    # Attach cookies if available in the environment
    # Attach cookies if available in the environment
    cookie_file = get_cookie_file()

    print("COOKIE FILE:", cookie_file)
    print("COOKIE EXISTS:", os.path.exists(cookie_file) if cookie_file else False)
    print("TESTING WITHOUT COOKIES")

    try:
        print("YDL OPTIONS:", ydl_opts)
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("YDL OPTIONS:", ydl_opts)
            info = ydl.extract_info(url, download=True)
            downloaded_file = ydl.prepare_filename(info)

            print("YT-DLP VERSION:", yt_dlp.version.__version__)
            print("Downloading:", url)

    except Exception as e:
        print("DOWNLOAD ERROR:", str(e))
        raise
    
    return downloaded_file
