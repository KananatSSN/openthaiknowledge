"""Q9: B is the cell wall, mainly cellulose, whose rings turn over one after another (ข)."""

PICTURE = {
    'wall': 'cellulose',
    'shell': 'chitin',
    'branch': 'amylopectin',
    'coil': 'amylose',
}
# polymer: (every other ring turned over, branched, N-acetyl groups)
FACTS = {
    'cellulose': (True, False, False),
    'amylose': (False, False, False),
    'amylopectin': (False, True, False),
    'chitin': (True, False, True),
}
WANTED = {
    'wall': lambda f: f == (True, False, False),
    'shell': lambda f: f[2],
    'branch': lambda f: f[1],
    'coil': lambda f: f == (False, False, False),
}


def solve(case='wall', parts=('cellulose', 'amylose', 'amylopectin', 'chitin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wall', parts=('cellulose', 'amylose', 'amylopectin', 'chitin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'wall', "parts": ('cellulose', 'amylose', 'amylopectin', 'chitin')}
VARIANTS = [{"case": c, "parts": ('amylopectin', 'cellulose', 'chitin', 'amylose')} for c in PICTURE if c != 'wall']
ANSWER = solve(**PARAMS)
