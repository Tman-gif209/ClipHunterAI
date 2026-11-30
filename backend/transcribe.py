import os
import time
import whisper

model = None

def get_model():
    global model

    if model is None:
        print("=" * 60)
        print("LOADING WHISPER MODEL")
        print("=" * 60)

        model = whisper.load_model("base")

        print("WHISPER MODEL LOADED")
        print("=" * 60)

    return model


def extract_words(segments):
    """
    Extract all words with timestamps.
    """

    words = []

    for segment in segments:

        for word in segment.get(
            "words",
            []
        ):

            try:

                words.append(
                    {
                        "word": word["word"].strip(),
                        "start": float(
                            word["start"]
                        ),
                        "end": float(
                            word["end"]
                        ),
                    }
                )

            except Exception:
                continue

    return words


def transcribe_video(video_path):
    """
    Transcribe video using Whisper.
    Returns:
    - full text
    - segments
    - word timestamps
    """

    if not os.path.exists(video_path):

        raise Exception(
            f"Video not found: "
            f"{video_path}"
        )

    print("=" * 60)
    print("STARTING TRANSCRIPTION")
    print("=" * 60)
    print(f"VIDEO: {video_path}")

    start_time = time.time()

    try:

        whisper_model = get_model()

        result = whisper_model.transcribe(
            video_path,
            word_timestamps=True,
            fp16=False,
            verbose=False,
        )

        processing_time = (
            time.time() - start_time
        )

        raw_segments = result.get(
            "segments",
            []
        )

        clean_segments = []

        for segment in raw_segments:

            try:

                start = float(
                    segment.get(
                        "start",
                        0
                    )
                )

                end = float(
                    segment.get(
                        "end",
                        0
                    )
                )

                text = (
                    segment.get(
                        "text",
                        ""
                    ).strip()
                )

                if not text:
                    continue

                if end <= start:
                    continue

                clean_segments.append(
                    segment
                )

            except Exception:
                continue

        words = extract_words(
            clean_segments
        )

        print(
            f"TRANSCRIPTION COMPLETED IN "
            f"{processing_time:.2f} SECONDS"
        )

        print(
            f"LANGUAGE: "
            f"{result.get('language', 'unknown')}"
        )

        print(
            f"SEGMENTS: "
            f"{len(clean_segments)}"
        )

        print(
            f"WORDS: "
            f"{len(words)}"
        )

        print("=" * 60)

        return {
            "success": True,
            "text": result.get(
                "text",
                ""
            ).strip(),
            "segments": clean_segments,
            "words": words,
            "language": result.get(
                "language",
                "unknown"
            ),
            "segment_count": len(
                clean_segments
            ),
            "word_count": len(
                words
            ),
            "processing_time": round(
                processing_time,
                2
            ),
        }

    except Exception as e:

        print("=" * 60)
        print("TRANSCRIPTION FAILED")
        print("=" * 60)
        print(str(e))
        print("=" * 60)

        raise Exception(
            f"Transcription failed: "
            f"{str(e)}"
        )