"""Q55: secondary growth widens the stem (ค)."""

PICTURE = {
    'wider': 'wider',
    'bud': 'bud',
    'sprout': 'sprout',
    'fading': 'fading',
}
# change: what happens
FACTS = {
    'wider': 'the cambium adds rings',
    'bud': 'a side bud opens',
    'sprout': 'a root leaves the seed',
    'fading': 'an old leaf turns yellow',
}
WANTED = {
    'wider': lambda f: "cambium" in f,
    'bud': lambda f: "bud" in f,
    'sprout': lambda f: "seed" in f,
    'fading': lambda f: "yellow" in f,
}


def solve(case='wider', parts=('wider', 'bud', 'sprout', 'fading')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wider', parts=('wider', 'bud', 'sprout', 'fading')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The change made by the cambium."""
    options = {"ก": "bud", "ข": "sprout", "ค": "wider", "ง": "fading"}
    return [mark for mark, change in options.items() if "cambium" in FACTS[change]]


PARAMS = {"case": 'wider', "parts": ('wider', 'bud', 'sprout', 'fading')}
VARIANTS = [{"case": c, "parts": ('sprout', 'wider', 'fading', 'bud')} for c in PICTURE if c != 'wider']
ANSWER = solve(**PARAMS)
