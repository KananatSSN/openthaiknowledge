"""ข้อ 22 — aₙ/a₁ = (4/27)/(9/8) = 32/243 = (2/3)⁵ = (√(2/3))¹⁰, so n − 1 = 10 and n = 11.

The answer is n with a₁rⁿ⁻¹ = target. ``check`` walks the sequence term by term."""

import math
from fractions import Fraction

PARAMS = {'a1': Fraction(9, 8), 'r2': Fraction(2, 3), 'target': Fraction(4, 27)}
ANSWER = 11
VARIANTS = [{'target': Fraction(1, 2)}, {'a1': 3, 'r2': Fraction(1, 4), 'target': Fraction(3, 32)},
            {'a1': Fraction(1, 5), 'r2': 9, 'target': Fraction(6561, 5)}]


def solve(a1=Fraction(9, 8), r2=Fraction(2, 3), target=Fraction(4, 27)):
    # r = √r2, so rⁿ⁻¹ = r2^((n − 1)/2).
    return round(1 + 2 * math.log(target / a1) / math.log(r2))


def check(a1=Fraction(9, 8), r2=Fraction(2, 3), target=Fraction(4, 27)):
    r = math.sqrt(r2)
    term, n = float(a1), 1
    while not math.isclose(term, float(target), rel_tol=1e-12):
        term *= r
        n += 1
        assert n < 10 ** 5
    return n
