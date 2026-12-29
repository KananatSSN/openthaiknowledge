"""Q38: a virus is not a cell, a bacterium is (ก)."""

PICTURE = {
    'cell': 'bacterium',
    'coat': 'virus',
    'bare': 'viroid',
    'folded': 'prion',
}
# agent: (has nucleic acid, has protein, is a cell)
FACTS = {
    'virus': (True, True, False),
    'bacterium': (True, True, True),
    'viroid': (True, False, False),
    'prion': (False, True, False),
}
WANTED = {
    'cell': lambda f: f[2],
    'coat': lambda f: f == (True, True, False),
    'bare': lambda f: not f[1],
    'folded': lambda f: not f[0],
}


def solve(case='cell', parts=('virus', 'bacterium', 'viroid', 'prion')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cell', parts=('virus', 'bacterium', 'viroid', 'prion')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cell', "parts": ('virus', 'bacterium', 'viroid', 'prion')}
VARIANTS = [{"case": c, "parts": ('viroid', 'virus', 'prion', 'bacterium')} for c in PICTURE if c != 'cell']
ANSWER = solve(**PARAMS)
