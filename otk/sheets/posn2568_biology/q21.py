"""Q21: B is in metaphase of mitosis and C in metaphase I, so their chromosomes still have two chromatids (ง)."""

PICTURE = {
    'both': 'metaphase',
    'one': 'anaphase',
    'apart': 'anaphase1',
    'half': 'metaphase2',
}
# cell: (chromatids in a chromosome, DNA molecules in a cell, homologues moving apart)
FACTS = {
    'metaphase': (2, 8, False),
    'anaphase': (1, 8, False),
    'anaphase1': (2, 8, True),
    'metaphase2': (2, 4, False),
}
WANTED = {
    'both': lambda f: f[0] == 2 and f[1] == 8 and not f[2],
    'one': lambda f: f[0] == 1,
    'apart': lambda f: f[2],
    'half': lambda f: f[1] == 4,
}


def solve(case='both', parts=('metaphase', 'anaphase', 'anaphase1', 'metaphase2')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('metaphase', 'anaphase', 'anaphase1', 'metaphase2')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'both', "parts": ('metaphase', 'anaphase', 'anaphase1', 'metaphase2')}
VARIANTS = [{"case": c, "parts": ('anaphase1', 'metaphase', 'metaphase2', 'anaphase')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
