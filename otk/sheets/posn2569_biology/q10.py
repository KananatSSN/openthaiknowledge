"""Q10: the cell the ovary sends to the human oviduct is a secondary oocyte held in metaphase II: haploid,
with one kind of sex chromosome, but each chromosome still has two chromatids. So ข is false."""

PICTURE = {
    'ovulated': 'metaphase2',
    'before birth': 'prophase1_arrest',
    'first division': 'metaphase1',
    'just fertilised': 'pronuclei',
}
# cell: (polar bodies, homologues still paired?, nuclear envelope?)
FACTS = {
    'prophase1_arrest': (0, True, True),
    'metaphase1': (0, True, False),
    'metaphase2': (1, False, False),
    'pronuclei': (2, False, True),
}
WANTED = {
    'ovulated': lambda f: f[0] == 1,
    'before birth': lambda f: f[1] and f[2],
    'first division': lambda f: f[1] and not f[2],
    'just fertilised': lambda f: f[0] == 2,
}


def solve(case='ovulated', parts=('prophase1_arrest', 'metaphase1', 'metaphase2', 'pronuclei')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ovulated', parts=('prophase1_arrest', 'metaphase1', 'metaphase2', 'pronuclei')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ovulated', "parts": ('prophase1_arrest', 'metaphase1', 'metaphase2', 'pronuclei')}
VARIANTS = [{"case": c, "parts": ('metaphase2', 'prophase1_arrest', 'pronuclei', 'metaphase1')} for c in PICTURE if c != 'ovulated']
ANSWER = solve(**PARAMS)
