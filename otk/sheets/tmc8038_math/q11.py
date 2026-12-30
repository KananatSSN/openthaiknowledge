"""ข้อ 11 — 2/5 of (n − 45) is n/5, so 2n − 90 = n and n = 90.

``check`` tries the numbers; a is the 45."""
from fractions import Fraction

PARAMS = {'a': 45}
ANSWER = 90
VARIANTS = [{'a': 60}]


def solve(a=45):
    return Fraction(2 * a, 5) / (Fraction(2, 5) - Fraction(1, 5))


def check(a=45):
    return next(n for n in range(a + 1, 10000) if 2 * (n - a) == n)

