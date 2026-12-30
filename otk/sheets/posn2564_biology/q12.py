"""Q12: 1/64 of the young of two triple hybrids have no dominant allele and 30 cm stalks (ค)."""

from fractions import Fraction
from itertools import product

PICTURE = {
    'mixed': 'three',
    'full': 'six',
    'none': 'zero',
    'five': 'five',
}
# leaf: stalk length in centimetres
FACTS = {
    'zero': 30,
    'three': 45,
    'five': 55,
    'six': 60,
}
WANTED = {
    'mixed': lambda f: f == length("AaBbCc"),
    'full': lambda f: f == length("AABBCC"),
    'none': lambda f: f == length("aabbcc"),
    'five': lambda f: f == length("AaBBCC"),
}


def solve(case='mixed', parts=('zero', 'three', 'five', 'six')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mixed', parts=('zero', 'three', 'five', 'six')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def length(genotype):
    """30 cm and 5 more for each dominant allele."""
    return 30 + 5 * sum(letter.isupper() for letter in genotype)


def paper():
    """List all 27 genotypes and cross two triple hybrids."""
    pairs = lambda s: (s.upper() * 2, s.upper() + s, s * 2)
    plants = ["".join(p) for p in product(*map(pairs, "abc"))]
    gametes = ["".join(g) for g in product("Aa", "Bb", "Cc")]
    young = [length(g + h) for g, h in product(gametes, repeat=2)]
    share = lambda size: Fraction(young.count(size), len(young))
    claims = {"ก": len({length(p) for p in plants}) == 6, "ข": sum(length(p) == 45 for p in plants) == 4,
              "ค": share(30) == Fraction(1, 64), "ง": share(length("AaBbCc")) == Fraction(4, 64)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'mixed', "parts": ('zero', 'three', 'five', 'six')}
VARIANTS = [{"case": c, "parts": ('five', 'zero', 'six', 'three')} for c in PICTURE if c != 'mixed']
ANSWER = solve(**PARAMS)
