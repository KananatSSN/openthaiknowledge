"""ข้อ 10 — adjacent angles of a parallelogram add to 180: a + 4a − 15 = 180 gives a = 39, and ∠A = ∠C = 141°.

The answer is ∠A. ``check`` tries every a."""

from fractions import Fraction

PARAMS = {'k': 4, 'c': -15}
ANSWER = 141
VARIANTS = [{'c': -20}, {'k': 3, 'c': -20}, {'k': 2, 'c': 0}]


def solve(k=4, c=-15):
    a = Fraction(180 - c, k + 1)
    v = k * a + c
    return int(v) if v.denominator == 1 else float(v)


def check(k=4, c=-15):
    for i in range(1, 1800):
        a = Fraction(i, 10)
        if a + k * a + c == 180:
            v = k * a + c
            return int(v) if v.denominator == 1 else float(v)
    return None
