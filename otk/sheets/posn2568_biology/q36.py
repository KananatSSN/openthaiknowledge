"""Q36: fit, fertile hybrids whose own offspring are weak show hybrid breakdown (ข)."""

PICTURE = {
    'breakdown': 'weak_grandchildren',
    'sterile': 'no_seed',
    'dies': 'early_death',
    'none': 'no_barrier',
}
# line: (state of F1, state of F2); None means no F2
FACTS = {
    'early_death': ('dead', None),
    'no_seed': ('sterile', None),
    'weak_grandchildren': ('fit', 'weak'),
    'no_barrier': ('fit', 'fit'),
}
WANTED = {
    'breakdown': lambda f: f[1] == "weak",
    'sterile': lambda f: f[0] == "sterile",
    'dies': lambda f: f[0] == "dead",
    'none': lambda f: f == ("fit", "fit"),
}


def solve(case='breakdown', parts=('early_death', 'no_seed', 'weak_grandchildren', 'no_barrier')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='breakdown', parts=('early_death', 'no_seed', 'weak_grandchildren', 'no_barrier')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'breakdown', "parts": ('early_death', 'no_seed', 'weak_grandchildren', 'no_barrier')}
VARIANTS = [{"case": c, "parts": ('weak_grandchildren', 'early_death', 'no_barrier', 'no_seed')} for c in PICTURE if c != 'breakdown']
ANSWER = solve(**PARAMS)
