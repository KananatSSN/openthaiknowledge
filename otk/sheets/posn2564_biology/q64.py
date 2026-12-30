"""Q64: a ripe egg still has two chromatids, so it matches cells 2 or 3, not 4 or 5 (ง is false)."""

PICTURE = {
    'primary': 'primary',
    'secondary': 'secondary',
    'sperm': 'sperm',
    'body': 'body',
}
# cell: (copies of allele A, copies of allele a)
FACTS = {
    'primary': (2, 2),
    'body': (1, 1),
    'secondary': (2, 0),
    'sperm': (0, 1),
}
WANTED = {
    'primary': lambda f: f == (2, 2),
    'secondary': lambda f: sorted(f) == [0, 2],
    'sperm': lambda f: sorted(f) == [0, 1],
    'body': lambda f: f == (1, 1),
}


def solve(case='primary', parts=('primary', 'body', 'secondary', 'sperm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='primary', parts=('primary', 'body', 'secondary', 'sperm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def stages():
    """Follow an Aa cell: (copies of A, copies of a, chromatids in the cell)."""
    young = (1, 1, 46)
    copied = tuple(2 * n for n in young)
    halves = [(copied[0], 0, 46), (0, copied[1], 46)]
    quarters = [(n // 2 for n in cell) for cell in halves]
    return young, copied, halves, [tuple(q) for q in quarters]


def paper():
    """Match the six lanes with the stages, then test the claims."""
    young, copied, halves, quarters = stages()
    lanes = {1: (2, 2), 2: (2, 0), 3: (0, 2), 4: (1, 0), 5: (0, 1), 6: (1, 1)}
    ripe_egg = halves                                        # waits in the second division when it is fertilised
    claims = {"ก": lanes[1] == copied[:2], "ข": lanes[6] == young[:2], "ค": all(cell[2] == 46 for cell in halves if cell[:2] in (lanes[2], lanes[3])),
              "ง": {cell[:2] for cell in ripe_egg} == {lanes[4], lanes[5]}}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'primary', "parts": ('primary', 'body', 'secondary', 'sperm')}
VARIANTS = [{"case": c, "parts": ('secondary', 'primary', 'sperm', 'body')} for c in PICTURE if c != 'primary']
ANSWER = solve(**PARAMS)
