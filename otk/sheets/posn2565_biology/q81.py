"""Q81: (3/4) to the fourth is 81/256, about 0.32 (ค)."""

from collections import Counter
from fractions import Fraction
from itertools import product

PICTURE = {
    'four': 'four',
    'three': 'three',
    'two': 'two',
    'one': 'one',
}
# hybrid traits: young out of 256 that show every dominant look
FACTS = {
    'one': 192,
    'two': 144,
    'three': 108,
    'four': 81,
}
WANTED = {
    'four': lambda f: Fraction(f, 256) == Fraction(3, 4) ** 4,
    'three': lambda f: Fraction(f, 256) == Fraction(3, 4) ** 3,
    'two': lambda f: Fraction(f, 256) == Fraction(3, 4) ** 2,
    'one': lambda f: Fraction(f, 256) == Fraction(3, 4),
}


def solve(case='four', parts=('one', 'two', 'three', 'four')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='four', parts=('one', 'two', 'three', 'four')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Count all 256 young of a four-trait cross and test the four claims."""
    gene = [a + b for a, b in product((0, 1), repeat=2)]            # dominant alleles got: 0, 1, 1 or 2
    young = list(product(gene, repeat=4))
    looks = Counter(tuple(g > 0 for g in child) for child in young)
    printed = [81, 27, 27, 9, 27, 9, 9, 3, 9, 3, 9, 3, 3, 1]
    claims = {"ก": len(set(young)) == 27, "ข": Fraction(looks[(False,) * 4], 256) == Fraction(1, 81),
              "ค": round(looks[(True,) * 4] / 256, 2) == 0.32, "ง": sorted(looks.values()) == sorted(printed)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'four', "parts": ('one', 'two', 'three', 'four')}
VARIANTS = [{"case": c, "parts": ('three', 'one', 'four', 'two')} for c in PICTURE if c != 'four']
ANSWER = solve(**PARAMS)
