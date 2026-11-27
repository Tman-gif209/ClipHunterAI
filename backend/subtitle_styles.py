POWER_WORDS = {
    "money",
    "secret",
    "viral",
    "ronaldo",
    "mrbeast",
    "speed",
    "million",
    "crazy",
    "insane",
    "free",
    "warning",
    "danger",
    "success",
    "failure",
    "youtube",
    "tiktok",
    "google",
    "amazon",
    "apple",
    "elon",
    "musk",
    "truth",
    "win",
    "lose",
    "billion",
    "shocking",
    "exposed",
}


def is_power_word(word):

    clean_word = (
        word.lower()
        .replace(".", "")
        .replace(",", "")
        .replace("!", "")
        .replace("?", "")
        .replace(":", "")
        .replace(";", "")
        .strip()
    )

    return clean_word in POWER_WORDS