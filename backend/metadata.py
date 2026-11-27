HASHTAG_MAP = {
    "money": "#money",
    "success": "#success",
    "failure": "#failure",
    "business": "#business",
    "mrbeast": "#mrbeast",
    "youtube": "#youtube",
    "tiktok": "#tiktok",
    "viral": "#viral",
    "ronaldo": "#ronaldo",
    "speed": "#ishowspeed",
    "secret": "#secret",
}


def generate_description(text):
    if not text:
        return ""

    if len(text) > 150:
        return text[:150] + "..."

    return text


def generate_hashtags(text):

    hashtags = []

    words = text.lower().split()

    for word in words:

        clean = word.strip(".,!?")

        if clean in HASHTAG_MAP:
            hashtags.append(
                HASHTAG_MAP[clean]
            )

    hashtags.extend([
        "#shorts",
        "#fyp",
        "#viral"
    ])

    return list(
        dict.fromkeys(
            hashtags
        )
    )[:8]