"""Q98: poison grows more concentrated up a food chain: biomagnification (ข)."""

PICTURE = {
    'top': 'bird',
    'base': 'plankton',
    'second': 'big_fish',
    'first': 'small_fish',
}
# link: (step in the chain, poison dots drawn on each one)
FACTS = {
    'plankton': (1, 0.1),
    'small_fish': (2, 1),
    'big_fish': (3, 7),
    'bird': (4, 15),
}
WANTED = {
    'top': lambda f: f[1] == 15,
    'base': lambda f: f[1] < 1,
    'second': lambda f: f[0] == 3,
    'first': lambda f: f[0] == 2,
}


def solve(case='top', parts=('plankton', 'small_fish', 'big_fish', 'bird')):
    return parts.index(PICTURE[case]) + 1


def check(case='top', parts=('plankton', 'small_fish', 'big_fish', 'bird')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'top', "parts": ('plankton', 'small_fish', 'big_fish', 'bird')}
VARIANTS = [{"case": c, "parts": ('big_fish', 'plankton', 'bird', 'small_fish')} for c in PICTURE if c != 'top']
ANSWER = solve(**PARAMS)
