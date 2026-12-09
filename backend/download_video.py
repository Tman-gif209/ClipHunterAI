import os
import tempfile
import uuid
import yt_dlp

DOWNLOAD_FOLDER = os.path.join(
    tempfile.gettempdir(),
    "downloads"
)

os.makedirs(
    DOWNLOAD_FOLDER,
    exist_ok=True
)


def get_cookie_file():
    cookie_text = os.environ.get(
        "YOUTUBE_COOKIES"
    )

    if not cookie_text:
        print("No cookie env found")
        return None

    cookie_path = os.path.join(
        tempfile.gettempdir(),
        "yt_cookies.txt"
    )

    with open(
        cookie_path,
        "w",
        encoding="utf-8"
    ) as f:
        f.write(cookie_text)

    print("Cookie file written:", cookie_path)

    return cookie_path


def download_video(url: str) -> str:
    unique_id = str(uuid.uuid4())

    output_template = os.path.join(
        DOWNLOAD_FOLDER,
        f"{unique_id}.%(ext)s"
    )

    cookie_file = get_cookie_file()

    print("COOKIE FILE:", cookie_file)

    if cookie_file:
        print("COOKIES LOADED")
    else:
        print("NO COOKIES FOUND")

    ydl_opts = {
    "format": "bestvideo+bestaudio/best",
    "outtmpl": output_template,
    "quiet": False,
    "noplaylist": True,
    "retries": 10,
    "extractor_args": {
        "youtube": {
            "player_client": [
                "android",
                "web"
            ]
        }
    }
}

    if cookie_file:
        ydl_opts["cookiefile"] = cookie_file

    import subprocess

    try:
        result = subprocess.run(
            ["node", "--version"],
            capture_output=True,
            text=True
        )

        print("NODE VERSION:", result.stdout)

    except Exception as e:
        print("NODE NOT FOUND:", str(e))

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print("YDL OPTIONS:", ydl_opts)
        info = ydl.extract_info(
            url,
            download=True
        )

        downloaded_file = ydl.prepare_filename(
            info
        )

    return downloaded_file