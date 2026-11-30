import os
import time
from faster_whisper import WhisperModel

model = None

def get_model():
    global model

    if model is None:
        print("Loading Faster Whisper model...")
        model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )
        print("Faster Whisper model loaded.")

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
    if not os.path.exists(video_path):
        raise Exception(f"Video not found: {video_path}")

    print("=" * 60)
    print("STARTING TRANSCRIPTION")
    print("=" * 60)

    start_time = time.time()

    try:
        model = get_model()

        segments_generator, info = model.transcribe(
            video_path,
            word_timestamps=True
        )

        segments = list(segments_generator)

        clean_segments = []
        full_text = ""

        for segment in segments:
            text = segment.text.strip()

            clean_segments.append({
                "start": float(segment.start),
                "end": float(segment.end),
                "text": text,
                "words": []
            })

            full_text += text + " "

        processing_time = time.time() - start_time

        print(
            f"TRANSCRIPTION COMPLETED IN {processing_time:.2f} SECONDS"
        )
        print(f"LANGUAGE: {info.language}")
        print(f"SEGMENTS: {len(clean_segments)}")

        return {
            "success": True,
            "text": full_text.strip(),
            "segments": clean_segments,
            "words": [],
            "language": info.language,
            "segment_count": len(clean_segments),
            "word_count": 0,
            "processing_time": round(processing_time, 2),
        }

    except Exception as e:
        print("=" * 60)
        print("TRANSCRIPTION FAILED")
        print("=" * 60)
        print(str(e))
        print("=" * 60)

        raise Exception(
            f"Transcription failed: {str(e)}"
        )