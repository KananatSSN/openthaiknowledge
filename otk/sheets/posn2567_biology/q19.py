"""Q19: group AB makes both enzymes, GTA and GTB (ค)."""

PICTURE = {
    'both': 'ab',
    'gta': 'a',
    'gtb': 'b',
    'neither': 'o',
}
# cell: (GTA made, GTB made)
FACTS = {
    'ab': (True, True),
    'a': (True, False),
    'b': (False, True),
    'o': (False, False),
}
WANTED = {
    'both': lambda f: all(f),
    'gta': lambda f: f == (True, False),
    'gtb': lambda f: f == (False, True),
    'neither': lambda f: not any(f),
}


def solve(case='both', parts=('ab', 'a', 'b', 'o')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('ab', 'a', 'b', 'o')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'both', "parts": ('ab', 'a', 'b', 'o')}
VARIANTS = [{"case": c, "parts": ('b', 'ab', 'o', 'a')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
