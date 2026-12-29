"""Q5: a brick-red result needs a free aldehyde or ketone group (ก); length does not matter, and sucrose has none free."""

PICTURE = {
    'double_red': 'maltose',
    'double_blue': 'sucrose',
    'single': 'glucose',
    'chain': 'starch',
}
# sugar: (sugar units, ends that can open)
FACTS = {
    'glucose': (1, 1),
    'maltose': (2, 1),
    'sucrose': (2, 0),
    'starch': (14, 1),
}
WANTED = {
    'double_red': lambda f: f == (2, 1),
    'double_blue': lambda f: f[1] == 0,
    'single': lambda f: f[0] == 1,
    'chain': lambda f: f[0] > 2,
}


def solve(case='double_red', parts=('glucose', 'maltose', 'sucrose', 'starch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='double_red', parts=('glucose', 'maltose', 'sucrose', 'starch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'double_red', "parts": ('glucose', 'maltose', 'sucrose', 'starch')}
VARIANTS = [{"case": c, "parts": ('sucrose', 'glucose', 'starch', 'maltose')} for c in PICTURE if c != 'double_red']
ANSWER = solve(**PARAMS)
