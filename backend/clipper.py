import subprocess
import os
from titles import get_best_titles


CLIPS_FOLDER = "clips"

os.makedirs(CLIPS_FOLDER, exist_ok=True)


def create_clip(
    video_path,
    start,
    end,
    output_path,
):
    """
    Create a clip from the source video.
    """

    if end <= start:
        raise Exception(
            f"Invalid clip range: start={start}, end={end}"
        )

    duration = end - start

    result = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",

            "-ss",
            str(start),

            "-i",
            video_path,

            "-t",
            str(duration),

            "-c:v",
            "libx264",

            "-preset",
            "veryfast",

            "-pix_fmt",
            "yuv420p",

            "-movflags",
            "+faststart",

            "-ar",
            "44100",

            "-ac",
            "2",

            "-c:a",
            "aac",

            "-b:a",
            "128k",

            "-y",

            output_path,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise Exception(
            f"FFmpeg clip creation failed:\n{result.stderr}"
        )

    if not os.path.exists(output_path):
        raise Exception(
            f"Output file not created: {output_path}"
        )

    return output_path


def convert_to_vertical(
    video_path,
    output_path,
):
    """
    Convert video to 9:16 format.
    Fills the frame completely.
    """

    result = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",

            "-i",
            video_path,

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

            "-pix_fmt",
            "yuv420p",

            "-movflags",
            "+faststart",

            "-ar",
            "44100",

            "-ac",
            "2",

            "-c:a",
            "aac",

            "-b:a",
            "128k",

            "-y",

            output_path,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise Exception(
            f"FFmpeg vertical conversion failed:\n"
            f"{result.stderr}"
        )

    if not os.path.exists(output_path):
        raise Exception(
            f"Output file not created: {output_path}"
        )

    return output_path


def burn_subtitles(
    video_path,
    subtitle_path,
    output_path,
):
    """
    Burn ASS subtitles into the video.

    Uses subtitle styling directly from
    subtitles.py instead of overriding it.
    """

    subtitle_path = os.path.abspath(
        subtitle_path
    )

    subtitle_path = subtitle_path.replace(
        "\\",
        "/"
    )

    subtitle_path = subtitle_path.replace(
        ":",
        "\\:"
    )

    filter_arg = (
        f"subtitles='{subtitle_path}'"
    )

    print("=" * 60)
    print("BURNING SUBTITLES")
    print("=" * 60)
    print("VIDEO:", video_path)
    print("SUBTITLE:", subtitle_path)
    print("OUTPUT:", output_path)

    result = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",

            "-i",
            video_path,

            "-vf",
            filter_arg,

            "-c:v",
            "libx264",

            "-preset",
            "veryfast",

            "-crf",
            "20",

            "-pix_fmt",
            "yuv420p",

            "-movflags",
            "+faststart",

            "-ar",
            "44100",

            "-ac",
            "2",

            "-c:a",
            "aac",

            "-b:a",
            "192k",

            "-y",

            output_path,
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise Exception(
            f"Subtitle burn failed:\n"
            f"{result.stderr}"
        )

    if not os.path.exists(
        output_path
    ):
        raise Exception(
            f"Output file not created: "
            f"{output_path}"
        )

    return output_path


def create_final_clip(
    source_video,
    subtitle_file,
    start,
    end,
    clip_name,
    transcript_text=None,
):
    """
    Full clip generation pipeline.

    Source Video
        ↓
    Clip Extraction
        ↓
    Vertical Conversion
        ↓
    Subtitle Burn
        ↓
    Final Output
    """

    raw_clip = os.path.join(
        CLIPS_FOLDER,
        f"raw_{clip_name}"
    )

    create_clip(
        source_video,
        start,
        end,
        raw_clip,
    )

    vertical_clip = os.path.join(
        CLIPS_FOLDER,
        f"vertical_{clip_name}"
    )

    convert_to_vertical(
        raw_clip,
        vertical_clip,
    )

    final_clip = os.path.join(
        CLIPS_FOLDER,
        f"final_{clip_name}"
    )

    burn_subtitles(
        vertical_clip,
        subtitle_file,
        final_clip,
    )

    title_options = []

    if transcript_text:

        title_options = get_best_titles(
            transcript_text
        )

        print("=" * 60)
        print("AI TITLE OPTIONS")
        print("=" * 60)

        for item in title_options:

            print(
                f"{item['score']}/100 - "
                f"{item['title']}"
            )

        print("=" * 60)

    return {
    "video": final_clip,
    "titles": title_options,
}