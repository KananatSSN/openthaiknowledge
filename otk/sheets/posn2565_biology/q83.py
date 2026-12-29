"""Q83: 27:9:9:9:3:3:3:1 is a ratio of looks, not of genotypes, so ข is the false claim."""

from collections import Counter
from fractions import Fraction
from itertools import product

PICTURE = {
    'three': 'tri',
    'two': 'di',
    'test': 'test',
    'one': 'blend',
}
# cross: the ratio of the young
FACTS = {
    'tri': (27, 9, 9, 9, 3, 3, 3, 1),
    'di': (9, 3, 3, 1),
    'test': (1, 1, 1, 1),
    'blend': (1, 2, 1),
}
WANTED = {
    'three': lambda f: sum(f) == 4 ** 3,
    'two': lambda f: sum(f) == 4 ** 2,
    'test': lambda f: len(f) == 4 and len(set(f)) == 1,
    'one': lambda f: f == (1, 2, 1),
}


def solve(case='three', parts=('tri', 'di', 'test', 'blend')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('tri', 'di', 'test', 'blend')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Build the three-trait cross that gives the ratio and test the four claims."""
    gene = [a + b for a, b in product((0, 1), repeat=2)]
    young = Counter(product(gene, repeat=3))
    looks = Counter()
    for child, n in young.items():
        looks[tuple(g > 0 for g in child)] += n
    made = sorted(looks.values(), reverse=True) == list(FACTS["tri"])
    claims = {"ก": made, "ข": sorted(young.values()) == sorted(FACTS["tri"]), "ค": made,
              "ง": 1 - Fraction(looks[(True,) * 3], 64) == Fraction(37, 64)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'three', "parts": ('tri', 'di', 'test', 'blend')}
VARIANTS = [{"case": c, "parts": ('test', 'tri', 'blend', 'di')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
