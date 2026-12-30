"""Q9: the endosperm is homozygous for all six genes with chance 1/64, not 1/8192 (ค is the false claim)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'mixed': 'two_big',
    'other': 'one_big',
    'pure': 'three_big',
    'plain': 'none_big',
}
# seed: alleles in the endosperm, two copies from the mother and one from the father
FACTS = {
    'three_big': 'AAA',
    'two_big': 'AAa',
    'one_big': 'Aaa',
    'none_big': 'aaa',
}
WANTED = {
    'mixed': lambda f: sorted(f) == sorted("A" * 2 + "a"),
    'other': lambda f: sorted(f) == sorted("a" * 2 + "A"),
    'pure': lambda f: set(f) == {"A"},
    'plain': lambda f: set(f) == {"a"},
}


def solve(case='mixed', parts=('three_big', 'two_big', 'one_big', 'none_big')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mixed', parts=('three_big', 'two_big', 'one_big', 'none_big')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """AaBbCcDDEeFF as father and AABBCCDdEeFf as mother, gene by gene."""
    father, mother = ("Aa", "Bb", "Cc", "DD", "Ee", "FF"), ("AA", "BB", "CC", "Dd", "Ee", "Ff")
    mixed = same = no_small = Fraction(1)
    for dad, mum in zip(father, mother):
        pairs = list(product(mum, dad))                       # the egg and both polar nuclei carry one allele
        mixed *= Fraction(sum(a != b for a, b in pairs), 4)
        same *= Fraction(sum(a == b for a, b in pairs), 4)
        no_small *= Fraction(sum(x.isupper() for x in dad), 2)
    kinds = [2 ** sum(len(set(pair)) == 2 for pair in plant) for plant in (father, mother)]
    claims = {"ก": mixed == Fraction(1, 64), "ข": kinds == [16, 8], "ค": same == Fraction(1, 2 ** 13), "ง": (1 - no_small) * 10**6 == 937500}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'mixed', "parts": ('three_big', 'two_big', 'one_big', 'none_big')}
VARIANTS = [{"case": c, "parts": ('one_big', 'three_big', 'none_big', 'two_big')} for c in PICTURE if c != 'mixed']
ANSWER = solve(**PARAMS)
