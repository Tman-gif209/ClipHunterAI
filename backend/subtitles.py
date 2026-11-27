POWER_HIGHLIGHT = "&H0000FFFF"


POWER_WORDS = {
    "money": POWER_HIGHLIGHT,
    "secret": POWER_HIGHLIGHT,
    "million": POWER_HIGHLIGHT,
    "viral": POWER_HIGHLIGHT,
    "crazy": POWER_HIGHLIGHT,
    "insane": POWER_HIGHLIGHT,
    "free": POWER_HIGHLIGHT,
    "warning": POWER_HIGHLIGHT,
    "danger": POWER_HIGHLIGHT,
    "shocking": POWER_HIGHLIGHT,
    "exposed": POWER_HIGHLIGHT,
    "truth": POWER_HIGHLIGHT,
    "win": POWER_HIGHLIGHT,
    "lose": POWER_HIGHLIGHT,
    "success": POWER_HIGHLIGHT,
    "failure": POWER_HIGHLIGHT,
    "ronaldo": POWER_HIGHLIGHT,
    "speed": POWER_HIGHLIGHT,
    "mrbeast": POWER_HIGHLIGHT,
    "billion": POWER_HIGHLIGHT,
    "youtube": POWER_HIGHLIGHT,
    "tiktok": POWER_HIGHLIGHT,
    "elon": POWER_HIGHLIGHT,
    "musk": POWER_HIGHLIGHT,
    "google": POWER_HIGHLIGHT,
    "amazon": POWER_HIGHLIGHT,
    "apple": POWER_HIGHLIGHT,
    "best": POWER_HIGHLIGHT,
    "huge": POWER_HIGHLIGHT,
    "important": POWER_HIGHLIGHT,
    "lot": POWER_HIGHLIGHT,
}


def format_ass_time(seconds):
    seconds = max(0, float(seconds))

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60

    return f"{hours}:{minutes:02}:{secs:05.2f}"


def clean_ass_text(text):
    if not text:
        return ""

    text = text.replace("{", "")
    text = text.replace("}", "")
    text = text.replace("\n", " ")
    text = text.replace("\r", " ")

    return text.strip()


def clean_word(word):
    return (
        word.lower()
        .replace(".", "")
        .replace(",", "")
        .replace("!", "")
        .replace("?", "")
        .replace(":", "")
        .replace(";", "")
        .replace('"', "")
        .replace("'", "")
    )


def get_colored_word(word):
    cleaned = clean_word(word)

    if cleaned in POWER_WORDS:
        return (
            f"{{\\c{POWER_WORDS[cleaned]}}}"
            f"{word.upper()}"
            "{\\c&H00FFFFFF&}"
        )

    return word.upper()


def create_ass(segments, filename):
    """
    Chunked TikTok / Shorts style captions.
    """

    with open(filename, "w", encoding="utf-8") as f:

        f.write(
            """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,Arial Black,96,&H00FFFFFF,&H0000FFFF,&H00000000,&H66000000,1,0,0,0,100,100,0,0,1,8,2,2,60,60,420,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
        )

        for segment in segments:

            text = clean_ass_text(
                segment.get("text", "")
            )

            if not text:
                continue

            words = text.split()

            if not words:
                continue

            duration = max(
                0.15,
                segment["end"] - segment["start"]
            )

            chunk_size = 4

            chunks = [
                words[i:i + chunk_size]
                for i in range(
                    0,
                    len(words),
                    chunk_size
                )
            ]

            chunk_duration = (
                duration / max(1, len(chunks))
            )

            current_time = segment["start"]

            for chunk in chunks:

                start_time = format_ass_time(
                    current_time
                )

                current_time += chunk_duration

                end_time = format_ass_time(
                    current_time
                )

                colored_words = [
                    get_colored_word(word)
                    for word in chunk
                ]

                caption_text = (
                    "{\\fscx110\\fscy110}"
                    "{\\t(0,120,\\fscx100\\fscy100)}"
                    + " ".join(colored_words)
                )

                f.write(
                    "Dialogue: 0,"
                    f"{start_time},"
                    f"{end_time},"
                    "Default,"
                    ",0,0,0,,"
                    f"{caption_text}\n"
                )


def create_karaoke_ass(words, filename):
    """
    Word-by-word highlighted captions.
    """

    with open(filename, "w", encoding="utf-8") as f:

        f.write(
            """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,Arial Black,96,&H00FFFFFF,&H0000FFFF,&H00000000,&H66000000,1,0,0,0,100,100,0,0,1,8,2,2,60,60,420,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
        )

        for word in words:

            if not word.get("word"):
                continue

            start = format_ass_time(
                word["start"]
            )

            end = format_ass_time(
                word["end"]
            )

            duration = max(
                1,
                int(
                    (
                        word["end"]
                        - word["start"]
                    ) * 100
                )
            )

            clean = clean_word(
                word["word"]
            )

            base_word = (
                word["word"]
                .upper()
            )

            if clean in POWER_WORDS:

                text = (
                    f"{{\\1c{POWER_WORDS[clean]}}}"
                    f"{{\\k{duration}}}"
                    f"{{\\fscx110\\fscy110}}"
                    f"{base_word}"
                )

            else:

                text = (
                    f"{{\\k{duration}}}"
                    f"{base_word}"
                )

            f.write(
                "Dialogue: 0,"
                f"{start},"
                f"{end},"
                "Default,"
                ",0,0,0,,"
                f"{text}\n"
            )