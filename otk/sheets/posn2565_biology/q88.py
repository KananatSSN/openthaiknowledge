"""Q88: only 3/32 of the young look like either parent plant, so ง is the false claim."""

from collections import Counter
from fractions import Fraction
from itertools import product

PICTURE = {
    'blend': 'blend',
    'full': 'complete',
    'side': 'patches',
    'many': 'series',
}
# rule: what the hybrid looks like
FACTS = {
    'complete': 'like one parent',
    'blend': 'between the parents',
    'patches': 'both looks side by side',
    'series': 'more than two alleles in a line',
}
WANTED = {
    'blend': lambda f: "between" in f,
    'full': lambda f: "one parent" in f,
    'side': lambda f: "side by side" in f,
    'many': lambda f: "more than two" in f,
}


def solve(case='blend', parts=('complete', 'blend', 'patches', 'series')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='blend', parts=('complete', 'blend', 'patches', 'series')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """AaBB'C1c x AaBB'C2c, with C1 and C2 both showing over c."""
    one, two = (("A", "a"), ("B", "b"), ("C1", "c")), (("A", "a"), ("B", "b"), ("C2", "c"))
    young = Counter(tuple(frozenset(pair) for pair in zip(g, h)) for g in product(*one) for h in product(*two))

    def look(child):
        a, b, c = child
        return "A" in a, b, frozenset(c - {"c"})
    looks = Counter()
    for child, n in young.items():
        looks[look(child)] += n
    alike = sum(looks[look(tuple(frozenset(pair) for pair in plant))] for plant in (one, two))
    claims = {"ก": len(young) == 36, "ข": len(looks) == 24, "ค": any(all(len(pair) == 1 for pair in child) for child in young),
              "ง": Fraction(alike, 64) > Fraction(1, 2)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'blend', "parts": ('complete', 'blend', 'patches', 'series')}
VARIANTS = [{"case": c, "parts": ('patches', 'complete', 'series', 'blend')} for c in PICTURE if c != 'blend']
ANSWER = solve(**PARAMS)
