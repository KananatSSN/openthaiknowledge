"""Q64: a male ant is haploid, and so is a polar body (ค)."""

PICTURE = {
    'small': 'polar_body',
    'pairs': 'spermatocyte',
    'body': 'leydig',
    'tail': 'sperm_cell',
}
# cell: (sets of chromosomes, chromatids in each, homologues lying in pairs)
FACTS = {
    'leydig': (2, 1, False),
    'spermatocyte': (2, 2, True),
    'polar_body': (1, 2, False),
    'sperm_cell': (1, 1, False),
}
WANTED = {
    'small': lambda f: f[0] == 1 and f[1] == 2,
    'pairs': lambda f: f[2],
    'body': lambda f: f[0] == 2 and f[1] == 1,
    'tail': lambda f: f[0] == 1 and f[1] == 1,
}


def solve(case='small', parts=('leydig', 'spermatocyte', 'polar_body', 'sperm_cell')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='small', parts=('leydig', 'spermatocyte', 'polar_body', 'sperm_cell')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'small', "parts": ('leydig', 'spermatocyte', 'polar_body', 'sperm_cell')}
VARIANTS = [{"case": c, "parts": ('polar_body', 'leydig', 'sperm_cell', 'spermatocyte')} for c in PICTURE if c != 'small']
ANSWER = solve(**PARAMS)
