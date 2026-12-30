"""Q37: light makes a rod cell's inside more negative (ค)."""

PICTURE = {
    'rod': 'rod',
    'impulse': 'impulse',
    'excite': 'small',
    'hold': 'hold',
}
# cell: (millivolts at rest, furthest millivolts reached)
FACTS = {
    'rod': (-40, -70),
    'impulse': (-70, 35),
    'small': (-70, -60),
    'hold': (-70, -84),
}
WANTED = {
    'rod': lambda f: f[0] == -40 and f[1] < f[0],
    'impulse': lambda f: f[1] > 0,
    'excite': lambda f: f[0] < f[1] < -55,
    'hold': lambda f: f[0] == -70 and f[1] < f[0],
}


def solve(case='rod', parts=('rod', 'impulse', 'small', 'hold')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rod', parts=('rod', 'impulse', 'small', 'hold')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the four claims on the eye."""
    short_sight, cones_at_fovea, uneven = "in front of the retina", "densest", "cornea or lens"
    rest, reached = FACTS["rod"]
    claims = {"ก": short_sight == "behind the retina", "ข": cones_at_fovea == "sparsest", "ค": reached < rest, "ง": uneven == "loose muscle"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'rod', "parts": ('rod', 'impulse', 'small', 'hold')}
VARIANTS = [{"case": c, "parts": ('small', 'rod', 'hold', 'impulse')} for c in PICTURE if c != 'rod']
ANSWER = solve(**PARAMS)
