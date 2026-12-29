"""Q52: sun leaves of a plant are thicker and smaller than its shade leaves (ข)."""

PICTURE = {
    'bright': 'sun',
    'dim': 'shade',
    'ring': 'c4',
    'float': 'floating',
}
# leaf: (light or place it suits, layers of palisade cells, ring of bundle sheath)
FACTS = {
    'sun': ('bright', 2, False),
    'shade': ('dim', 1, False),
    'c4': ('hot', 0, True),
    'floating': ('water', 1, False),
}
WANTED = {
    'bright': lambda f: f[1] == 2,
    'dim': lambda f: f[0] == "dim",
    'ring': lambda f: f[2],
    'float': lambda f: f[0] == "water",
}


def solve(case='bright', parts=('sun', 'shade', 'c4', 'floating')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bright', parts=('sun', 'shade', 'c4', 'floating')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bright', "parts": ('sun', 'shade', 'c4', 'floating')}
VARIANTS = [{"case": c, "parts": ('c4', 'sun', 'floating', 'shade')} for c in PICTURE if c != 'bright']
ANSWER = solve(**PARAMS)
