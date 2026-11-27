import re

WORD_SCORES = {
    "money": 20,
    "million": 25,
    "billion": 30,
    "secret": 20,
    "crazy": 15,
    "insane": 15,
    "impossible": 20,
    "viral": 15,
    "mrbeast": 30,
    "ronaldo": 30,
    "speed": 25,
    "dangerous": 20,
    "success": 15,
    "failure": 15,
    "win": 15,
    "lose": 15,
    "rich": 20,
    "broke": 20,
    "free": 15,
    "truth": 15,
    "exposed": 20,
    "elon": 20,
    "musk": 20,
    "youtube": 15,
    "tiktok": 15,
    "netflix": 15,
    "amazon": 15,
    "google": 15,
    "apple": 15,
    "ai": 20,
    "chatgpt": 25,
    "openai": 25,
    "tesla": 20,
    "bitcoin": 20,
    "crypto": 20,
}

HOOK_PHRASES = [
    "you won't believe",
    "what happened next",
    "here's why",
    "the truth is",
    "the secret",
    "watch this",
    "listen carefully",
    "wait until",
    "nobody talks about",
    "this changed everything",
    "this is why",
    "i was wrong",
    "everyone makes this mistake",
    "don't do this",
]

QUESTION_WORDS = [
    "how",
    "why",
    "what",
    "when",
    "who",
]

CURIOSITY_WORDS = [
    "secret",
    "hidden",
    "revealed",
    "exposed",
    "warning",
    "mistake",
    "truth",
    "nobody",
    "don't",
    "cannot",
    "can't",
]

EMOTION_WORDS = [
    "crazy",
    "insane",
    "unbelievable",
    "impossible",
    "shocking",
    "amazing",
    "hate",
    "love",
    "fear",
    "angry",
    "happy",
    "terrified",
    "excited",
    "shocked",
]


STORY_WORDS = [
    "then",
    "because",
    "suddenly",
    "after",
    "before",
    "finally",
    "eventually",
]

RETENTION_WORDS = [
    "but",
    "however",
    "until",
    "instead",
    "yet",
    "although",
]

HOOK_PHRASES = [
    "you won't believe",
    "here's why",
    "the secret",
    "watch this",
    "listen carefully",
    "wait until",
    "this is why",
    "nobody knows",
    "what happened next",
]

EMOTION_TRIGGERS = [
    "hate",
    "love",
    "fear",
    "angry",
    "happy",
    "terrified",
    "excited",
    "shocked",
]


MIN_CLIP_LENGTH = 10
MAX_CLIP_LENGTH = 45
HIGHLIGHT_THRESHOLD = 35
MAX_HIGHLIGHTS = 15


def extract_words(text):
    """
    Extract clean words for accurate matching.
    """

    return re.findall(
        r"\b[\w']+\b",
        text.lower()
    )


def score_segment(text):
    """
    Calculate a viral score for a transcript segment.
    """

    if not text:
        return 0

    score = 0
    text_lower = text.lower()

    words = extract_words(text)
    word_set = set(words)

    for phrase in HOOK_PHRASES:

        if phrase in text_lower:
            score += 25

    # Power keywords

    for word, value in WORD_SCORES.items():

        if word in word_set:
            score += value

    # Hooks

    for word in HOOK_PHRASES:

        if word in word_set:
            score += 10

    # Questions

    for word in QUESTION_WORDS:

        if word in word_set:
            score += 15

    # Curiosity

    for word in CURIOSITY_WORDS:

        if word in word_set:
            score += 12

    # Emotion

    for word in EMOTION_WORDS:

        if word in word_set:
            score += 15

    # Storytelling

    for word in STORY_WORDS:

        if word in word_set:
            score += 15

    # Retention triggers

    for word in RETENTION_WORDS:

        if word in word_set:
            score += 15

    # Numbers

    if any(char.isdigit() for char in text):
        score += 10

    # Question marks

    if "?" in text:
        score += 15

    # Exclamation marks

    score += min(
        text.count("!") * 5,
        20
    )

    # Word-count bonuses

    word_count = len(words)

    if word_count >= 8:
        score += 5

    if word_count >= 15:
        score += 5

    if word_count >= 25:
        score += 5

    if score >= 60:
        score += 10

    if score >= 80:
        score += 15

    return score


def calculate_viral_score(score):

    if score >= 120:
        return 99

    if score >= 100:
        return 95

    if score >= 80:
        return 90

    if score >= 60:
        return 80

    if score >= 40:
        return 70

    return max(
        1,
        min(69, score)
    )


def clips_overlap(
    clip1,
    clip2,
):
    overlap = (
        min(
            clip1["end"],
            clip2["end"]
        )
        -
        max(
            clip1["start"],
            clip2["start"]
        )
    )

    return overlap > 5


def build_clip_window(
    segment_start,
    segment_end,
    clip_length,
):
    """
    Expand segment into a more watchable clip.
    """

    clip_start = max(
        0,
            segment_start - 2
    )

    clip_end = (
        clip_start
        + clip_length
    )

    duration = clip_end - clip_start

    # Enforce minimum clip length

    if duration < MIN_CLIP_LENGTH:

        clip_end = (
            clip_start
            + MIN_CLIP_LENGTH
        )

    # Enforce maximum clip length

    if duration > MAX_CLIP_LENGTH:

        clip_end = (
            clip_start
            + MAX_CLIP_LENGTH
        )

    return clip_start, clip_end


def find_highlights(
    segments,
    clip_length=30
    ):
    """
    Find the most viral moments from transcript segments.
    """

    highlights = []

    if not segments:
        return highlights

    for segment in segments:

        text = segment.get(
            "text",
            ""
        ).strip()

        if not text:
            continue

        score = score_segment(text)

        if score < HIGHLIGHT_THRESHOLD:
            continue

        start = segment.get(
            "start",
            0
        )

        end = segment.get(
            "end",
            0
        )

        if end <= start:
            continue

        clip_start, clip_end = (
            build_clip_window(
                start,
                end,
                clip_length
            )
        )

        highlights.append({
            "start": clip_start,
            "end": clip_end,
            "text": text,
            "score": score,
            "viral_score": calculate_viral_score(score),
        })

    # Sort highest-scoring clips first

    highlights.sort(
        key=lambda clip: clip["score"],
        reverse=True
    )

    filtered = []

    for candidate in highlights:

        overlap_found = False

        for existing in filtered:

            if clips_overlap(
                candidate,
                existing
            ):
                overlap_found = True
                break

        if not overlap_found:
            filtered.append(candidate)

    return filtered[:MAX_HIGHLIGHTS]