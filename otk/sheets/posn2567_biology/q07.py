"""Q7: in prophase I each structure is a pair of homologues, four chromatids, not two (ข is wrong)."""

PICTURE = {
    'four': 'pachytene',
    'six': 'mitosis',
    'half': 'second_division',
    'single': 'gamete',
}
# cell: (homologues joined in pairs, separate structures, chromatids in each)
FACTS = {
    'pachytene': (True, 3, 4),
    'mitosis': (False, 6, 2),
    'second_division': (False, 3, 2),
    'gamete': (False, 3, 1),
}
WANTED = {
    'four': lambda f: f[2] == 4,
    'six': lambda f: f[1] == 6,
    'half': lambda f: f[1:] == (3, 2),
    'single': lambda f: f[2] == 1,
}


def solve(case='four', parts=('pachytene', 'mitosis', 'second_division', 'gamete')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='four', parts=('pachytene', 'mitosis', 'second_division', 'gamete')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'four', "parts": ('pachytene', 'mitosis', 'second_division', 'gamete')}
VARIANTS = [{"case": c, "parts": ('second_division', 'pachytene', 'gamete', 'mitosis')} for c in PICTURE if c != 'four']
ANSWER = solve(**PARAMS)
