"""ข้อ 9 — r² = 36 + (r − 2)².

``check`` uses the chord theorem 6 · 6 = 2 · (2r − 2); a is the 6."""
from fractions import Fraction

PARAMS = {'a': 6}
ANSWER = 10
VARIANTS = [{'a': 4}]


def solve(a=6):
    return Fraction(a * a + 4, 4)


def check(a=6):
    return next(Fraction(i, 4) for i in range(5, 900) if 2 * (2 * Fraction(i, 4) - 2) == a * a)

