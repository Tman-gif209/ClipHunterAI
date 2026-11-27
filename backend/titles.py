import re


DEFAULT_TITLE = "🔥 MUST WATCH"


POWER_WORDS = {
    "money",
    "million",
    "billion",
    "secret",
    "viral",
    "crazy",
    "insane",
    "free",
    "warning",
    "danger",
    "success",
    "failure",
    "truth",
    "exposed",
    "ronaldo",
    "speed",
    "mrbeast",
    "elon",
    "musk",
    "youtube",
    "tiktok",
    "google",
    "amazon",
    "apple",
    "netflix",
    "chatgpt",
    "ai",
    "openai",
    "bitcoin",
    "crypto",
    "tesla",
}


MONEY_WORDS = {
    "money",
    "million",
    "billion",
    "rich",
    "broke",
    "free",
}


WARNING_WORDS = {
    "danger",
    "warning",
    "failure",
    "lose",
    "mistake",
    "scam",
}


CURIOSITY_WORDS = {
    "secret",
    "truth",
    "hidden",
    "exposed",
    "revealed",
    "nobody",
}


VIRAL_WORDS = {
    "viral",
    "crazy",
    "insane",
    "impossible",
    "shocking",
    "amazing",
}


TITLE_TEMPLATES = {
    "money": [
        "How They Made Millions",
        "The Money Secret Nobody Talks About",
        "How People Get Rich From This",
        "The Million Dollar Strategy",
    ],
    "warning": [
        "Don't Make This Mistake",
        "Warning Before You Start",
        "This Could Cost You Everything",
        "Most People Fail Because Of This",
    ],
    "curiosity": [
        "The Secret Nobody Knows",
        "What Happened Next Was Insane",
        "The Truth Finally Revealed",
        "Nobody Expected This",
    ],
    "viral": [
        "This Changed Everything",
        "You Won't Believe This",
        "The Craziest Thing Happened",
        "This Went Completely Viral",
    ],
}


def clean_text(text):

    if not text:
        return ""

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    text = re.sub(
        r"[^A-Za-z0-9\s']",
        "",
        text
    )

    return text.strip()


def extract_words(text):

    return re.findall(
        r"\b[\w']+\b",
        text.lower()
    )


def select_emoji(words):

    word_set = set(words)

    if word_set.intersection(
        WARNING_WORDS
    ):
        return "🚨"

    if word_set.intersection(
        MONEY_WORDS
    ):
        return "💰"

    if word_set.intersection(
        CURIOSITY_WORDS
    ):
        return "👀"

    if word_set.intersection(
        VIRAL_WORDS
    ):
        return "🤯"

    return "🔥"


def format_word(word):

    clean = word.lower()

    if clean in POWER_WORDS:
        return word.upper()

    if len(word) <= 2:
        return word.upper()

    return word.capitalize()


def choose_template(words):

    word_set = set(words)

    if word_set.intersection(
        MONEY_WORDS
    ):
        return TITLE_TEMPLATES[
            "money"
        ][0]

    if word_set.intersection(
        WARNING_WORDS
    ):
        return TITLE_TEMPLATES[
            "warning"
        ][0]

    if word_set.intersection(
        CURIOSITY_WORDS
    ):
        return TITLE_TEMPLATES[
            "curiosity"
        ][0]

    if word_set.intersection(
        VIRAL_WORDS
    ):
        return TITLE_TEMPLATES[
            "viral"
        ][0]

    return None


def find_power_words(words):

    found = []

    for word in words:

        clean = word.lower()

        if clean in POWER_WORDS:

            if clean not in found:
                found.append(clean)

    return found


def generate_title(text):

    if not text:
        return DEFAULT_TITLE

    text = clean_text(text)

    if not text:
        return DEFAULT_TITLE

    words = extract_words(text)

    if not words:
        return DEFAULT_TITLE

    emoji = select_emoji(words)

    template_title = choose_template(
        words
    )

    if template_title:
        return f"{emoji} {template_title}"

    power_words = find_power_words(
        words
    )

    if power_words:

        featured = (
            power_words[0]
            .replace("_", " ")
            .upper()
        )

        return (
            f"{emoji} "
            f"Everything About "
            f"{featured}"
        )

    display_words = []

    for word in words[:7]:

        display_words.append(
            format_word(word)
        )

    title = " ".join(
        display_words
    )

    title = title[:70].strip()

    if not title:
        return DEFAULT_TITLE

    return f"{emoji} {title}"

def generate_titles(text):
    """
    Generate multiple viral title options.
    """

    if not text:
        return [DEFAULT_TITLE]

    text = clean_text(text)

    words = extract_words(text)

    if not words:
        return [DEFAULT_TITLE]

    emoji = select_emoji(words)

    titles = []

    word_set = set(words)

    if word_set.intersection(MONEY_WORDS):
        titles.append(
            f"{emoji} The Money Secret Nobody Talks About"
        )

        titles.append(
            f"{emoji} How People Get Rich From This"
        )

    if word_set.intersection(WARNING_WORDS):
        titles.append(
            f"{emoji} Don't Make This Mistake"
        )

        titles.append(
            f"{emoji} Warning Before You Start"
        )

    if word_set.intersection(CURIOSITY_WORDS):
        titles.append(
            f"{emoji} The Secret Nobody Knows"
        )

        titles.append(
            f"{emoji} What Happened Next Was Insane"
        )

    if word_set.intersection(VIRAL_WORDS):
        titles.append(
            f"{emoji} This Changed Everything"
        )

        titles.append(
            f"{emoji} You Won't Believe This"
        )

    power_words = find_power_words(words)

    if power_words:

        featured = (
            power_words[0]
            .replace("_", " ")
            .upper()
        )

        titles.append(
            f"{emoji} Everything About {featured}"
        )

    transcript_title = " ".join(
        format_word(word)
        for word in words[:7]
    )

    titles.append(
        f"{emoji} {transcript_title}"
    )

    unique_titles = []

    for title in titles:

        if title not in unique_titles:
            unique_titles.append(title)

    return unique_titles[:5]

def score_title(title):

    score = 0

    title_lower = title.lower()

    if len(title) <= 50:
        score += 15

    if len(title) <= 40:
        score += 10

    if "?" in title:
        score += 15

    if any(
        word in title_lower
        for word in [
            "secret",
            "truth",
            "viral",
            "million",
            "money",
            "crazy",
            "warning",
            "exposed",
            "free",
            "shocking",
        ]
    ):
        score += 25

    if any(
        phrase in title_lower
        for phrase in [
            "nobody",
            "don't",
            "you won't",
            "what happened",
            "changed everything",
        ]
    ):
        score += 20

    emoji_list = [
        "🔥",
        "💰",
        "🚨",
        "👀",
        "🤯",
    ]

    if any(
        emoji in title
        for emoji in emoji_list
    ):
        score += 10

    return min(100, score)

def get_best_titles(
    text,
    limit=5
):

    generated = generate_titles(
        text
    )

    scored = []

    for title in generated:

        scored.append({
            "title": title,
            "score": score_title(
                title
            )
        })

    scored.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored[:limit]