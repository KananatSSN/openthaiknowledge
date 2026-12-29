"""Q93: competition for food grows with density, so it is density-dependent (ค)."""

PICTURE = {
    'crowd': 'deer_food',
    'drown': 'flood',
    'wind': 'storm',
    'poison': 'spray',
}
# event: (depends on density, cause)
FACTS = {
    'deer_food': (True, 'food'),
    'flood': (False, 'water'),
    'storm': (False, 'wind'),
    'spray': (False, 'poison'),
}
WANTED = {
    'crowd': lambda f: f[0],
    'drown': lambda f: f == (False, "water"),
    'wind': lambda f: f == (False, "wind"),
    'poison': lambda f: f == (False, "poison"),
}


def solve(case='crowd', parts=('deer_food', 'flood', 'storm', 'spray')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='crowd', parts=('deer_food', 'flood', 'storm', 'spray')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'crowd', "parts": ('deer_food', 'flood', 'storm', 'spray')}
VARIANTS = [{"case": c, "parts": ('storm', 'deer_food', 'spray', 'flood')} for c in PICTURE if c != 'crowd']
ANSWER = solve(**PARAMS)
