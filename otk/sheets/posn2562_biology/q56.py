"""Q56: the sugar that leaves the Calvin cycle is PGAL (ข)."""

PICTURE = {
    'pgal': 'pgal',
    'rubp': 'rubp',
    'glucose': 'glucose',
    'sucrose': 'sucrose',
}
# sugar: (carbons, phosphates)
FACTS = {
    'pgal': (3, 1),
    'rubp': (5, 2),
    'glucose': (6, 0),
    'sucrose': (12, 0),
}
WANTED = {
    'pgal': lambda f: f[0] == 3,
    'rubp': lambda f: f == (5, 2),
    'glucose': lambda f: f == (6, 0),
    'sucrose': lambda f: f[0] == 12,
}


def solve(case='pgal', parts=('pgal', 'rubp', 'glucose', 'sucrose')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pgal', parts=('pgal', 'rubp', 'glucose', 'sucrose')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Three turns fix three carbons, so one three-carbon sugar can leave."""
    fixed = 3 * 1
    ring = 3 * FACTS["rubp"][0]
    trioses = (ring + fixed) // 3
    leaving = trioses - ring // 3
    assert leaving * FACTS["pgal"][0] == fixed
    options = {"ก": "pga", "ข": "pgal", "ค": "glucose", "ง": "sucrose"}       # PGA is an acid, not a sugar
    return [mark for mark, name in options.items() if name in FACTS and FACTS[name][0] == fixed]


PARAMS = {"case": 'pgal', "parts": ('pgal', 'rubp', 'glucose', 'sucrose')}
VARIANTS = [{"case": c, "parts": ('glucose', 'pgal', 'sucrose', 'rubp')} for c in PICTURE if c != 'pgal']
ANSWER = solve(**PARAMS)
