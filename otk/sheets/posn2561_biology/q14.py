"""Q14: with polygenes the trait grades smoothly with the number of dominant alleles (ง)."""

PICTURE = {
    'polygene': 'smooth',
    'dominant': 'dominant',
    'blend': 'blend',
    'alleles': 'letters',
}
# chart: young counted in each class
FACTS = {
    'smooth': (1, 10, 27, 42, 42, 27, 10, 1),
    'dominant': (120, 40),
    'blend': (40, 80, 40),
    'letters': (58, 34, 14, 54),
}
WANTED = {
    'polygene': lambda f: len(f) > 4,
    'dominant': lambda f: len(f) == 2 and f[0] == 3 * f[1],
    'blend': lambda f: len(f) == 3 and f[1] == 2 * f[0] == 2 * f[2],
    'alleles': lambda f: len(f) == 4,
}


def solve(case='polygene', parts=('smooth', 'dominant', 'blend', 'letters')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='polygene', parts=('smooth', 'dominant', 'blend', 'letters')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about polygenes."""
    grades = len(FACTS["smooth"])
    claims = {"ก": False,  # all the pairs act on one trait
              "ข": grades <= 4,  # it is continuous
              "ค": False,  # the genes lie at several loci
              "ง": grades > 4}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'polygene', "parts": ('smooth', 'dominant', 'blend', 'letters')}
VARIANTS = [{"case": c, "parts": ('blend', 'smooth', 'letters', 'dominant')} for c in PICTURE if c != 'polygene']
ANSWER = solve(**PARAMS)
