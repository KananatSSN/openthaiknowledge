"""Q24: parts in threes, 3-3-6-3, mark a lily's group (ก)."""

PICTURE = {
    'threes': 'lily',
    'incomplete': 'bare',
    'whole': 'five',
    'barren': 'male',
}
# flower: (sepals, petals, stamens, carpels)
FACTS = {
    'lily': (3, 3, 6, 3),
    'bare': (0, 5, 5, 1),
    'five': (5, 5, 5, 1),
    'male': (5, 5, 6, 0),
}
WANTED = {
    'threes': lambda f: all(n % 3 == 0 for n in f) and min(f) > 0,
    'incomplete': lambda f: f[0] == 0 and min(f[2:]) > 0,
    'whole': lambda f: min(f) > 0 and f[0] == 5,
    'barren': lambda f: f[3] == 0,
}


def solve(case='threes', parts=('lily', 'bare', 'five', 'male')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='threes', parts=('lily', 'bare', 'five', 'male')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test each option's formula against what it claims."""
    perfect = lambda f: f[2] > 0 and f[3] > 0
    monocot = lambda f: all(n % 3 == 0 for n in f)
    claims = {"ก": monocot(FACTS["lily"]) and perfect(FACTS["lily"]), "ข": not perfect(FACTS["bare"]),
              "ค": monocot(FACTS["five"]), "ง": FACTS["male"][3] > 0}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'threes', "parts": ('lily', 'bare', 'five', 'male')}
VARIANTS = [{"case": c, "parts": ('five', 'lily', 'male', 'bare')} for c in PICTURE if c != 'threes']
ANSWER = solve(**PARAMS)
