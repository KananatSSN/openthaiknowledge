"""Q35: human cones are red, green and blue; none is a yellow cone (ง is wrong)."""

PICTURE = {
    'dim': 'rod',
    'short': 'blue',
    'middle': 'green',
    'long': 'red',
}
# cell: wavelength it absorbs best, in nm
FACTS = {
    'blue': 420,
    'rod': 498,
    'green': 534,
    'red': 564,
}
WANTED = {
    'dim': lambda f: f == 498,
    'short': lambda f: f < 450,
    'middle': lambda f: 520 < f < 550,
    'long': lambda f: f > 550,
}


def solve(case='dim', parts=('blue', 'rod', 'green', 'red')):
    return parts.index(PICTURE[case]) + 1


def check(case='dim', parts=('blue', 'rod', 'green', 'red')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dim', "parts": ('blue', 'rod', 'green', 'red')}
VARIANTS = [{"case": c, "parts": ('green', 'blue', 'red', 'rod')} for c in PICTURE if c != 'dim']
ANSWER = solve(**PARAMS)
