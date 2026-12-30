"""ข้อ 21 — The factor is 6/5: a = 50 and b = 44.

``check`` follows the followers month by month; n is this month's 72 ten-thousands."""
from fractions import Fraction

PARAMS = {'n': 72}
ANSWER = 94
VARIANTS = [{'n': 75}]


def solve(n=72):
    g = Fraction(n, 60)
    return 60 / g + 100 * (g * g - 1)


def check(n=72):
    before = Fraction(60 * 60, n)
    assert before * n == 60 * 60
    one = Fraction(n * n, 60)
    two = one * one / n
    return before + (two - n) * 100 / n

