"""Q46: which cell of secondary growth goes with its meristem? Parenchyma and phellogen (ค): the cork cambium makes
phelloderm inwards. Ground meristem, protoderm and procambium make primary tissues."""

PICTURE = {
    'living, from cork cambium': 'phelloderm',
    'dead, from cork cambium': 'cork',
    'carries sugar': 'phloem',
    'carries water': 'xylem',
}
# tissue: (meristem, side it is made on, alive when mature?)
FACTS = {
    'cork': ('cork cambium', 'out', False),
    'phelloderm': ('cork cambium', 'in', True),
    'phloem': ('vascular cambium', 'out', True),
    'xylem': ('vascular cambium', 'in', False),
}
WANTED = {
    'living, from cork cambium': lambda f: f[0] == "cork cambium" and f[2],
    'dead, from cork cambium': lambda f: f[0] == "cork cambium" and not f[2],
    'carries sugar': lambda f: f[0] == "vascular cambium" and f[1] == "out",
    'carries water': lambda f: f[0] == "vascular cambium" and f[1] == "in",
}


def solve(case='living, from cork cambium', parts=('cork', 'phelloderm', 'phloem', 'xylem')):
    return parts.index(PICTURE[case]) + 1


def check(case='living, from cork cambium', parts=('cork', 'phelloderm', 'phloem', 'xylem')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'living, from cork cambium', "parts": ('cork', 'phelloderm', 'phloem', 'xylem')}
VARIANTS = [{"case": c, "parts": ('phloem', 'cork', 'xylem', 'phelloderm')} for c in PICTURE if c != 'living, from cork cambium']
ANSWER = solve(**PARAMS)
