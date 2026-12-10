"""ข้อ 2.6 — 2b − a = 15 and a + b = 6 give b = 7, a = −1, so (2a − 1)b = −21.

The answer is (2a − 1)b. ``check`` tries integers."""

from fractions import Fraction

PARAMS = {'p': 15, 'q': 6}
ANSWER = -21
VARIANTS = [{'p': 12}, {'q': 9}, {'p': 3, 'q': 0}]


def solve(p=15, q=6):
    b = Fraction(p + q, 3)
    a = q - b
    v = (2 * a - 1) * b
    return int(v) if v.denominator == 1 else float(v)


def check(p=15, q=6):
    return next(((2 * a - 1) * b for a in range(-100, 101) for b in range(-100, 101) if 2 * b - a == p and a + b == q), None)
