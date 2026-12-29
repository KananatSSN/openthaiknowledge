"""Q13: from Gg x Gg a child is a son with gout with chance 1/2 x 3/4 = 3/8 (ง)."""

PICTURE = {
    'three': 'both_mixed',
    'half': 'pure',
    'quarter': 'one_mixed',
    'never': 'clear',
}
# parents: of eight children, (sons with gout, daughters with gout)
FACTS = {
    'both_mixed': (3, 1),
    'pure': (4, 0),
    'one_mixed': (2, 0),
    'clear': (0, 0),
}
WANTED = {
    'three': lambda f: f[0] == 3,
    'half': lambda f: f[0] == 4,
    'quarter': lambda f: f[0] == 2,
    'never': lambda f: f == (0, 0),
}


def solve(case='three', parts=('both_mixed', 'pure', 'one_mixed', 'clear')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('both_mixed', 'pure', 'one_mixed', 'clear')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Chance of a son with gout from two Gg parents, in eighths."""
    return [mark for mark, eighths in {"ก": 4, "ข": 2, "ค": 6, "ง": 3}.items() if eighths == FACTS["both_mixed"][0]]


PARAMS = {"case": 'three', "parts": ('both_mixed', 'pure', 'one_mixed', 'clear')}
VARIANTS = [{"case": c, "parts": ('one_mixed', 'both_mixed', 'clear', 'pure')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
