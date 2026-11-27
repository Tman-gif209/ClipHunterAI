import os
import uuid
import yt_dlp

DOWNLOAD_FOLDER = "downloads"


def download_video(url: str) -> str:
    unique_id = str(uuid.uuid4())

    output_template = os.path.join(
        DOWNLOAD_FOLDER,
        f"{unique_id}.%(ext)s"
    )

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

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            url,
            download=True
        )

        downloaded_file = ydl.prepare_filename(
            info
        )

    base = os.path.splitext(
        downloaded_file
    )[0]

    mp4_file = base + ".mp4"

    if os.path.exists(mp4_file):
        return mp4_file

    return downloaded_file