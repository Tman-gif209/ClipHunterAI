# effects.py

POWER_WORD_EFFECTS = {
    "money": {
        "zoom": 1.15,
        "effect": "gold_flash",
        "color": "gold"
    },
    "secret": {
        "zoom": 1.12,
        "effect": "red_pulse",
        "color": "red"
    },
    "million": {
        "zoom": 1.20,
        "effect": "rocket_boost",
        "color": "lime"
    },
    "viral": {
        "zoom": 1.10,
        "effect": "green_glow",
        "color": "green"
    },
    "crazy": {
        "zoom": 1.18,
        "effect": "screen_shake",
        "color": "yellow"
    },
    "insane": {
        "zoom": 1.18,
        "effect": "screen_shake",
        "color": "orange"
    },
    "impossible": {
        "zoom": 1.20,
        "effect": "impact",
        "color": "orange"
    },
    "ronaldo": {
        "zoom": 1.25,
        "effect": "crown",
        "color": "purple"
    },
    "speed": {
        "zoom": 1.18,
        "effect": "lightning",
        "color": "cyan"
    },
    "mrbeast": {
        "zoom": 1.25,
        "effect": "beast_mode",
        "color": "blue"
    }
}


def extract_effects(text):
    """
    Extract visual effects from text.
    """

    text = text.lower()

    active_effects = []

    for word, config in POWER_WORD_EFFECTS.items():

        if word in text:

            active_effects.append({
                "trigger": word,
                "zoom": config["zoom"],
                "effect": config["effect"],
                "color": config["color"]
            })

    return active_effects


def calculate_clip_intensity(score):

    if score >= 80:
        return "extreme"

    if score >= 60:
        return "high"

    if score >= 40:
        return "medium"

    return "low"


def should_add_zoom(score):

    return score >= 20


def should_add_shake(text):

    text = text.lower()

    trigger_words = [
        "crazy",
        "insane",
        "impossible",
        "wtf",
        "no way"
    ]

    for word in trigger_words:

        if word in text:
            return True

    return False


def should_add_glow(text):

    text = text.lower()

    trigger_words = [
        "money",
        "million",
        "viral",
        "secret",
        "success"
    ]

    for word in trigger_words:

        if word in text:
            return True

    return False


def get_zoom_level(text):

    effects = extract_effects(text)

    if not effects:
        return 1.05

    strongest = max(
        effects,
        key=lambda x: x["zoom"]
    )

    return strongest["zoom"]


def get_primary_color(text):

    effects = extract_effects(text)

    if not effects:
        return "white"

    strongest = max(
        effects,
        key=lambda x: x["zoom"]
    )

    return strongest["color"]


def get_primary_effect(text):

    effects = extract_effects(text)

    if not effects:
        return "none"

    strongest = max(
        effects,
        key=lambda x: x["zoom"]
    )

    return strongest["effect"]


def generate_clip_visual_profile(text, score):
    """
    This is the function main.py imports.
    """

    return {
        "intensity": calculate_clip_intensity(score),
        "zoom": get_zoom_level(text),
        "shake": should_add_shake(text),
        "glow": should_add_glow(text),
        "primary_effect": get_primary_effect(text),
        "primary_color": get_primary_color(text),
        "effects": extract_effects(text)
    }