"""Q14: peristalsis moves food along the gullet, stomach, small and large intestine (ง)."""

PICTURE = {
    'absorb': 'small',
    'tube': 'gullet',
    'acid': 'stomach',
    'water': 'large',
}
# part: what it does
FACTS = {
    'gullet': 'carries food down to the stomach',
    'stomach': 'churns food with acid',
    'small': 'absorbs most of the food',
    'large': 'takes back water from the waste',
}
WANTED = {
    'absorb': lambda f: "most of the food" in f,
    'tube': lambda f: "down to" in f,
    'acid': lambda f: "acid" in f,
    'water': lambda f: "water" in f,
}


def solve(case='absorb', parts=('gullet', 'stomach', 'small', 'large')):
    return parts.index(PICTURE[case]) + 1


def check(case='absorb', parts=('gullet', 'stomach', 'small', 'large')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that names every part with peristalsis."""
    options = {"ก": ("small", "large", "rectum"), "ข": ("gullet", "stomach", "large"),
               "ค": ("gullet", "stomach", "large", "rectum"), "ง": ("gullet", "stomach", "small", "large")}
    return [mark for mark, parts in options.items() if set(FACTS) <= set(parts)]


PARAMS = {"case": 'absorb', "parts": ('gullet', 'stomach', 'small', 'large')}
VARIANTS = [{"case": c, "parts": ('small', 'gullet', 'large', 'stomach')} for c in PICTURE if c != 'absorb']
ANSWER = solve(**PARAMS)
