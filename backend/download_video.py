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
    cookies_b64 = os.environ.get("YOUTUBE_COOKIES_BASE64")

    if not cookies_b64:
        print("No cookie env found")
        return None

    cookie_path = os.path.join(
        tempfile.gettempdir(),
        "yt_cookies.txt"
    )

    try:
        decoded = base64.b64decode(cookies_b64)

        with open(cookie_path, "wb") as f:
            f.write(decoded)

        print("Cookie file written:", cookie_path)

        with open(cookie_path, "rb") as f:
            first_bytes = f.read(50)

        print("Cookie preview:", first_bytes)

        return cookie_path

    except Exception as e:
        print("COOKIE ERROR:", e)
        raise

def download_video(url: str) -> str:
    unique_id = str(uuid.uuid4())
    output_template = os.path.join(DOWNLOAD_FOLDER, f"{unique_id}.%(ext)s")

    ydl_opts = {
        "format": "bestvideo[height<=720]+bestaudio/best[height<=720]",
        "outtmpl": output_template,
        "merge_output_format": "mp4",
        "quiet": False,
        "noplaylist": True,
        "nocheckcertificate": True,
        "geo_bypass": True,
        "extractor_retries": 5,
        "retries": 10,
    }

    # Attach cookies if available in the environment
    # Attach cookies if available in the environment
    cookie_file = get_cookie_file()

    print("COOKIE FILE:", cookie_file)
    print("HAS COOKIE ENV:", bool(os.environ.get("YOUTUBE_COOKIES_BASE64")))

    if cookie_file:
        print("Using YouTube cookies")
        ydl_opts["cookiefile"] = cookie_file
    else:
        print("No YouTube cookies found")

    try:

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            downloaded_file = ydl.prepare_filename(info)

    except Exception as e:
        print("=" * 80)
        print("DOWNLOAD TRACEBACK")
        print(traceback.format_exc())
        print("=" * 80)
        raise

    base = os.path.splitext(downloaded_file)[0]
    mp4_file = base + ".mp4"

    if os.path.exists(mp4_file):
        return mp4_file

    return downloaded_file
