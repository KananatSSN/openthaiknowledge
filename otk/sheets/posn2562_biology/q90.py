"""Q90: hybrid breakdown, a weak F2, is the after-mating barrier textbooks give for plants (ค)."""

PICTURE = {
    'breakdown': 'breakdown',
    'sterile': 'sterile',
    'dies': 'dies',
    'fits': 'fits',
}
# hybrid: (F1 grows up, F1 sets seed, F2 is strong)
FACTS = {
    'dies': (False, False, False),
    'sterile': (True, False, False),
    'breakdown': (True, True, False),
    'fits': (True, True, True),
}
WANTED = {
    'breakdown': lambda f: f[1] and not f[2],
    'sterile': lambda f: f[0] and not f[1],
    'dies': lambda f: not f[0],
    'fits': lambda f: all(f),
}


def solve(case='breakdown', parts=('dies', 'sterile', 'breakdown', 'fits')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='breakdown', parts=('dies', 'sterile', 'breakdown', 'fits')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The barrier that shows only in the second generation."""
    options = {"ก": "dies", "ข": "sterile", "ค": "breakdown"}
    return [mark for mark, name in options.items() if FACTS[name][:2] == (True, True)]


PARAMS = {"case": 'breakdown', "parts": ('dies', 'sterile', 'breakdown', 'fits')}
VARIANTS = [{"case": c, "parts": ('breakdown', 'dies', 'fits', 'sterile')} for c in PICTURE if c != 'breakdown']
ANSWER = solve(**PARAMS)
