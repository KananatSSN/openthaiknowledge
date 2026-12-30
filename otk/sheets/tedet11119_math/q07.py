"""ข้อ 7 — 20 and 30.

``check`` tries the numbers; n is the number of which four ninths are taken."""
from fractions import Fraction

PARAMS = {'n': 45}
ANSWER = 50
VARIANTS = [{'n': 54}]


def solve(n=45):
    a = Fraction(4 * n, 9)
    return a + a * Fraction(3, 2)


def check(n=45):
    return next(a + b for a in range(1, 99) for b in range(1, 199) if 9 * a == 4 * n and 2 * b == 3 * a)

