"""Q48: how does a monocot stem differ from a dicot stem? Its vascular bundles are scattered through the ground
tissue (ง). A cambium ring and much secondary xylem are marks of dicots."""

PICTURE = {
    'scattered': 'scattered',
    'ring': 'ring',
    'thickened': 'woody',
    'hollow': 'hollow',
}
# stem: (monocot?, bundles in one ring?, secondary xylem?, hollow in the middle?)
FACTS = {
    'scattered': (True, False, False, False),
    'ring': (False, True, False, False),
    'woody': (False, False, True, False),
    'hollow': (True, False, False, True),
}
WANTED = {
    'scattered': lambda f: f[0] and not f[3],
    'ring': lambda f: f[1],
    'thickened': lambda f: f[2],
    'hollow': lambda f: f[3],
}


def solve(case='scattered', parts=('scattered', 'ring', 'woody', 'hollow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='scattered', parts=('scattered', 'ring', 'woody', 'hollow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'scattered', "parts": ('scattered', 'ring', 'woody', 'hollow')}
VARIANTS = [{"case": c, "parts": ('woody', 'scattered', 'hollow', 'ring')} for c in PICTURE if c != 'scattered']
ANSWER = solve(**PARAMS)
