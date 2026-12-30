"""ข้อ 12 — A must hold the 13 of 65 and the 7 of 56.

``check`` tests the denominators in lowest terms; d is the 56."""
from fractions import Fraction

PARAMS = {'d': 56}
ANSWER = 91
VARIANTS = [{'d': 88}]


def solve(d=56):
    for p in (2, 2, 2, 5):
        d = d // p if d % p == 0 else d
    return 13 * d


def check(d=56):
    def ends(x):
        return pow(10, 60, x.denominator) == 0
    return next(a for a in range(1, 5000) if ends(Fraction(9 * a, 65)) and ends(Fraction(15 * a, d)))

