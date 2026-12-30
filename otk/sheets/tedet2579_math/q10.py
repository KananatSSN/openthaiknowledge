"""ข้อ 10 — 2x + 5y − x + 6y + 8 = x + 11y + 8.

``check`` finds a and b from values; c is the 24."""
from fractions import Fraction

PARAMS = {'c': 24}
ANSWER = 19
VARIANTS = [{'c': 21}]


def solve(c=24):
    return 5 + 6 + c // 3


def check(c=24):
    def f(x, y):
        return Fraction(6 * x * x * y + 15 * x * y * y, 3 * x * y) + Fraction(3 * x * y - 18 * y * y - c * y, -3 * y)
    a = f(1, 2) - f(1, 1)
    b = f(1, 1) - 1 - a
    assert f(5, 7) == 5 + 7 * a + b
    return a + b

