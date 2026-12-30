"""Q83: Mendel crossed two pure lines, then let the first generation self (ค)."""

PICTURE = {
    'first': 'first',
    'second': 'second',
    'test': 'test',
    'pure': 'pure',
}
# cross: (genotype of one parent, of the other, same plant)
FACTS = {
    'first': ('PP', 'pp', False),
    'second': ('Pp', 'Pp', True),
    'test': ('Pp', 'pp', False),
    'pure': ('pp', 'pp', True),
}
WANTED = {
    'first': lambda f: f[:2] == ("PP", "pp"),
    'second': lambda f: f[2] and f[0] == "Pp",
    'test': lambda f: not f[2] and f[0] == "Pp",
    'pure': lambda f: f[2] and f[0] == "pp",
}


def solve(case='first', parts=('first', 'second', 'test', 'pure')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='first', parts=('first', 'second', 'test', 'pure')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Read the order of the two crosses from the plates."""
    way = lambda cross: "selfing" if cross[2] else "outcross"
    order = way(FACTS["first"]), way(FACTS["second"])
    rows = {"ก": ("selfing", "outcross"), "ข": ("selfing", "test cross"), "ค": ("outcross", "selfing"), "ง": ("outcross", "test cross")}
    return [mark for mark, row in rows.items() if row == order]


PARAMS = {"case": 'first', "parts": ('first', 'second', 'test', 'pure')}
VARIANTS = [{"case": c, "parts": ('test', 'first', 'pure', 'second')} for c in PICTURE if c != 'first']
ANSWER = solve(**PARAMS)
