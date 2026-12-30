"""Q97: cells that make steroid hormones are full of smooth endoplasmic reticulum (ง)."""

PICTURE = {
    'smooth': 'smooth',
    'rough': 'rough',
    'power': 'power',
    'drop': 'drop',
}
# organelle: what it is
FACTS = {
    'smooth': 'tubes without dots that build steroids',
    'rough': 'flat sacs with dots that build proteins to send out',
    'power': 'folded bean that makes ATP',
    'drop': 'round store of fat',
}
WANTED = {
    'smooth': lambda f: "steroids" in f,
    'rough': lambda f: "proteins" in f,
    'power': lambda f: "ATP" in f,
    'drop': lambda f: "store" in f,
}


def solve(case='smooth', parts=('smooth', 'rough', 'power', 'drop')):
    return parts.index(PICTURE[case]) + 1


def check(case='smooth', parts=('smooth', 'rough', 'power', 'drop')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The organelle that builds the drawn hormone."""
    options = {"ก": FACTS["drop"], "ข": "breaks down fatty acids and peroxide", "ค": FACTS["rough"], "ง": FACTS["smooth"]}
    return [mark for mark, work in options.items() if "build steroids" in work]


PARAMS = {"case": 'smooth', "parts": ('smooth', 'rough', 'power', 'drop')}
VARIANTS = [{"case": c, "parts": ('power', 'smooth', 'drop', 'rough')} for c in PICTURE if c != 'smooth']
ANSWER = solve(**PARAMS)
