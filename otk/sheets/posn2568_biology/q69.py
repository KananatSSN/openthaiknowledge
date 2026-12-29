"""Q69: C is the lens; the colour of an eye comes from pigment in the iris (ค is wrong)."""

PICTURE = {
    'colour': 'iris',
    'sharp': 'fovea',
    'blind': 'blind_spot',
    'old': 'lens',
}
# part: (cones, rods, what else)
FACTS = {
    'fovea': (True, False, 'sharp sight'),
    'blind_spot': (False, False, 'nerve leaves'),
    'iris': (False, False, 'colour'),
    'lens': (False, False, 'focus'),
}
WANTED = {
    'colour': lambda f: f[2] == "colour",
    'sharp': lambda f: f[0] and not f[1],
    'blind': lambda f: f[2] == "nerve leaves",
    'old': lambda f: f[2] == "focus",
}


def solve(case='colour', parts=('fovea', 'blind_spot', 'iris', 'lens')):
    return parts.index(PICTURE[case]) + 1


def check(case='colour', parts=('fovea', 'blind_spot', 'iris', 'lens')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'colour', "parts": ('fovea', 'blind_spot', 'iris', 'lens')}
VARIANTS = [{"case": c, "parts": ('iris', 'fovea', 'lens', 'blind_spot')} for c in PICTURE if c != 'colour']
ANSWER = solve(**PARAMS)
