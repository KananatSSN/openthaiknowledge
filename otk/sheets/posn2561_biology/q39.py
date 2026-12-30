"""Q39: the body makes endorphin to dull pain; morphine comes from outside (ค)."""

PICTURE = {
    'own': 'endorphin',
    'drug': 'morphine',
    'muscle': 'acetylcholine',
    'heart': 'norepinephrine',
}
# messenger: (made by the body?, what it does)
FACTS = {
    'endorphin': (True, 'dulls pain'),
    'morphine': (False, 'dulls pain'),
    'acetylcholine': (True, 'makes muscle shorten'),
    'norepinephrine': (True, 'makes the heart race'),
}
WANTED = {
    'own': lambda f: f[0] and "pain" in f[1],
    'drug': lambda f: not f[0],
    'muscle': lambda f: "muscle" in f[1],
    'heart': lambda f: "heart" in f[1],
}


def solve(case='own', parts=('endorphin', 'morphine', 'acetylcholine', 'norepinephrine')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='own', parts=('endorphin', 'morphine', 'acetylcholine', 'norepinephrine')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The body's own painkiller."""
    options = {"ก": "norepinephrine", "ข": "morphine", "ค": "endorphin", "ง": "acetylcholine"}
    return [mark for mark, name in options.items() if FACTS[name] == (True, "dulls pain")]


PARAMS = {"case": 'own', "parts": ('endorphin', 'morphine', 'acetylcholine', 'norepinephrine')}
VARIANTS = [{"case": c, "parts": ('acetylcholine', 'endorphin', 'norepinephrine', 'morphine')} for c in PICTURE if c != 'own']
ANSWER = solve(**PARAMS)
