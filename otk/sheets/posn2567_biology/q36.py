"""Q36: taste travels along cranial nerves VII and IX (ง); one kind of papilla has no buds."""

PICTURE = {
    'rough': 'filiform',
    'mushroom': 'fungiform',
    'moat': 'vallate',
    'folds': 'foliate',
}
# papilla: (has taste buds, where they sit)
FACTS = {
    'filiform': (False, 'none'),
    'fungiform': (True, 'top'),
    'vallate': (True, 'moat'),
    'foliate': (True, 'folds'),
}
WANTED = {
    'rough': lambda f: not f[0],
    'mushroom': lambda f: f[1] == "top",
    'moat': lambda f: f[1] == "moat",
    'folds': lambda f: f[1] == "folds",
}


def solve(case='rough', parts=('filiform', 'fungiform', 'vallate', 'foliate')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rough', parts=('filiform', 'fungiform', 'vallate', 'foliate')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rough', "parts": ('filiform', 'fungiform', 'vallate', 'foliate')}
VARIANTS = [{"case": c, "parts": ('vallate', 'filiform', 'foliate', 'fungiform')} for c in PICTURE if c != 'rough']
ANSWER = solve(**PARAMS)
