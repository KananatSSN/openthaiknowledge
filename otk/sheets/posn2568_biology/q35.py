"""Q35: pollen that reaches the stigma but grows no tube is kept out by gametic isolation (ค)."""

PICTURE = {
    'tube': 'no_tube',
    'time': 'opening_time',
    'shape': 'flower_shape',
    'choice': 'visitor_choice',
}
# barrier: (its name, pollen reaches the other stigma)
FACTS = {
    'no_tube': ('gametic', True),
    'opening_time': ('temporal', False),
    'flower_shape': ('mechanical', False),
    'visitor_choice': ('behavioral', False),
}
WANTED = {
    'tube': lambda f: f[1],
    'time': lambda f: f[0] == "temporal",
    'shape': lambda f: f[0] == "mechanical",
    'choice': lambda f: f[0] == "behavioral",
}


def solve(case='tube', parts=('no_tube', 'opening_time', 'flower_shape', 'visitor_choice')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tube', parts=('no_tube', 'opening_time', 'flower_shape', 'visitor_choice')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tube', "parts": ('no_tube', 'opening_time', 'flower_shape', 'visitor_choice')}
VARIANTS = [{"case": c, "parts": ('flower_shape', 'no_tube', 'visitor_choice', 'opening_time')} for c in PICTURE if c != 'tube']
ANSWER = solve(**PARAMS)
