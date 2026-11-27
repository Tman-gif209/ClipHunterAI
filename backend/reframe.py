import subprocess
import os


def smart_vertical_crop(
    input_video,
    output_video,
):
    """
    Convert landscape video into 9:16 format.

    Current implementation uses centered crop.
    Designed so AI face tracking can be added later.
    """

    result = subprocess.run(
        [
            "ffmpeg",

            "-i",
            input_video,

            "-vf",
            (
                "scale=1080:1920:"
                "force_original_aspect_ratio=increase,"
                "crop=1080:1920"
            ),

            "-c:v",
            "libx264",

            "-preset",
            "veryfast",

            "-crf",
            "20",

            "-c:a",
            "aac",

            "-b:a",
            "192k",

            "-y",

            output_video,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:

        raise Exception(
            f"Reframing failed:\n"
            f"{result.stderr}"
        )

    return output_video