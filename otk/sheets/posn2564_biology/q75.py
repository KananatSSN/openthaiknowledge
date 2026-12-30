"""Q75: a salt lick supplies a scarce mineral, so the place can carry more animals (ก)."""

PICTURE = {
    'lick': 'more',
    'less': 'less',
    'storm': 'storm',
    'same': 'same',
}
# place: (carrying capacity before, after, fewest animals alive)
FACTS = {
    'more': (100, 160, 100),
    'less': (100, 50, 50),
    'storm': (100, 100, 25),
    'same': (100, 100, 100),
}
WANTED = {
    'lick': lambda f: f[1] > f[0],
    'less': lambda f: f[1] < f[0],
    'storm': lambda f: f[0] == f[1] and f[2] < f[1],
    'same': lambda f: len(set(f)) == 1,
}


def solve(case='lick', parts=('more', 'less', 'storm', 'same')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lick', parts=('more', 'less', 'storm', 'same')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What the lick must change for the herd to stay larger."""
    before, after, _ = FACTS["more"]
    effects = {"ก": after > before, "ข": after < before, "ค": FACTS["storm"][1] > FACTS["storm"][0], "ง": False}   # a lick is a mineral, not a new food
    return [mark for mark, holds in effects.items() if holds]


PARAMS = {"case": 'lick', "parts": ('more', 'less', 'storm', 'same')}
VARIANTS = [{"case": c, "parts": ('storm', 'more', 'same', 'less')} for c in PICTURE if c != 'lick']
ANSWER = solve(**PARAMS)
