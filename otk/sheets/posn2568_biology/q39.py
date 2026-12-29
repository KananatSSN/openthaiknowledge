"""Q39: the green leaf-like parts under the head are bracts, not sepals (ง)."""

PICTURE = {
    'green': 'bract',
    'seed': 'disc',
    'show': 'ray',
    'base': 'receptacle',
}
# part: (what it is, sets seed)
FACTS = {
    'ray': ('flower', False),
    'disc': ('flower', True),
    'bract': ('leaf', False),
    'receptacle': ('stem', False),
}
WANTED = {
    'green': lambda f: f[0] == "leaf",
    'seed': lambda f: f[1],
    'show': lambda f: f[0] == "flower" and not f[1],
    'base': lambda f: f[0] == "stem",
}


def solve(case='green', parts=('ray', 'disc', 'bract', 'receptacle')):
    return parts.index(PICTURE[case]) + 1


def check(case='green', parts=('ray', 'disc', 'bract', 'receptacle')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'green', "parts": ('ray', 'disc', 'bract', 'receptacle')}
VARIANTS = [{"case": c, "parts": ('bract', 'ray', 'receptacle', 'disc')} for c in PICTURE if c != 'green']
ANSWER = solve(**PARAMS)
