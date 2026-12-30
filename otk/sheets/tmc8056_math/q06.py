"""ข้อ 6 — x < 5/4, x < −4 and x > −5: −5 < x < −4 and a − b = −1.

``check`` tests a net of 16ths; c is the 30."""
from fractions import Fraction

PARAMS = {'c': 30}
ANSWER = -1
VARIANTS = [{'c': 44}]


def solve(c=30):
    return -(c + 5) // 7 + 4


def check(c=30):
    good = [x for x in (Fraction(k, 16) for k in range(-400, 401)) if 3 * x + 2 < 7 - x < 3 - 2 * x and -2 * x - 5 < c + 5 * x]
    a, b = good[0] - Fraction(1, 16), good[-1] + Fraction(1, 16)
    assert a.denominator == b.denominator == 1
    return int(a - b)
