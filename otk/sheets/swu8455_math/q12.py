"""ข้อ 12 — 5(a + 5) − 5(a − 5) = 50 = 2a gives a = 25, so in 15 years he will be 40.

The answer is the age in 15 years. ``check`` tries every age."""

from fractions import Fraction

PARAMS = {'k': 5, 'y': 5, 'm': 2, 'later': 15}
ANSWER = 40
VARIANTS = [{'later': 10}, {'y': 4}, {'k': 3, 'y': 6}]


def solve(k=5, y=5, m=2, later=15):
    a = Fraction(2 * k * y, m)
    v = a + later
    return int(v) if v.denominator == 1 else float(v)


def check(k=5, y=5, m=2, later=15):
    return next((a + later for a in range(1, 200) if k * (a + y) - k * (a - y) == m * a), None)
