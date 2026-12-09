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
        "format": "best",
        "outtmpl": output_template,
        "quiet": False,
        "noplaylist": True,
        "retries": 10,
    }

    if cookie_file:
        ydl_opts["cookiefile"] = cookie_file

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            url,
            download=True
        )

        downloaded_file = (
            ydl.prepare_filename(info)
        )

    return downloaded_file