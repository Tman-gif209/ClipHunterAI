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

    ydl_opts = {
        "format": "best",
        "outtmpl": output_template,
        "quiet": False,
        "noplaylist": True,
        "retries": 10,
        "extractor_args": {
            "youtube": {
                "player_client": [
                    "android"
                ]
            }
        }
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            url,
            download=True
        )

        downloaded_file = (
            ydl.prepare_filename(info)
        )

    return downloaded_file