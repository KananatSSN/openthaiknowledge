"""ข้อ 5 — The common factor is 2x − 1, so 6/4 − 11/2 + a = 0.

``check`` tests the integers; b is the 11."""
from fractions import Fraction

PARAMS = {'b': 11}
ANSWER = 4
VARIANTS = [{'b': 13}]


def solve(b=11):
    return Fraction(b, 2) - Fraction(3, 2)


def check(b=11):
    # roots of the first card: (2x - 1)(4x + 5)
    roots = [Fraction(k, 4) for k in range(-40, 41) if 2 * (Fraction(k, 4) + 1) * (k - 1) - 3 == 0]
    good = [x for x in roots if all(4 * x * y - 2 * x - 2 * y + 1 == 0 for y in range(5))]
    return next(a for a in range(-99, 100) if any(6 * x * x - b * x + a == 0 for x in good))

