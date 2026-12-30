"""Q7: prophase and anaphase I hold the same count, twice that of metaphase II (ง)."""

PICTURE = {
    'second': 'second',
    'ready': 'ready',
    'parting': 'parting',
    'gamete': 'gamete',
}
# cell of a living thing with 2n = 4: (centromeres, chromatids)
FACTS = {
    'ready': (4, 8),
    'second': (2, 4),
    'parting': (8, 8),
    'gamete': (2, 2),
}
WANTED = {
    'second': lambda f: f[1] == 4,
    'ready': lambda f: f == (4, 8),
    'parting': lambda f: f[0] == f[1] == 8,
    'gamete': lambda f: f[1] == 2,
}


def solve(case='second', parts=('ready', 'second', 'parting', 'gamete')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='second', parts=('ready', 'second', 'parting', 'gamete')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper(pairs=23):
    """Count chromatids in a whole cell at each stage of the options."""
    n = 2 * pairs
    count = {"G0": n, "G1": n, "G2": 2 * n, "prophase": 2 * n, "anaphase": 2 * n, "metaphase I": 2 * n, "anaphase I": 2 * n,
             "prophase II": n, "metaphase II": n, "anaphase II": n}
    claims = {"ก": count["G2"] > count["G1"] > count["anaphase I"], "ข": count["G1"] == count["prophase II"] > count["anaphase II"],
              "ค": count["metaphase I"] > count["G0"] > count["anaphase"], "ง": count["prophase"] == count["anaphase I"] > count["metaphase II"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'second', "parts": ('ready', 'second', 'parting', 'gamete')}
VARIANTS = [{"case": c, "parts": ('parting', 'ready', 'gamete', 'second')} for c in PICTURE if c != 'second']
ANSWER = solve(**PARAMS)
