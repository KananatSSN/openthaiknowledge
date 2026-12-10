"""ข้อ 1.27 — 0 = ½ × 10 + k gives k = −5.

The answer is k. ``check`` tries values."""

from fractions import Fraction

PARAMS = {'m': (1, 2), 'pt': (10, 0)}
ANSWER = -5
VARIANTS = [{'pt': (10, 3)}, {'m': (3, 2)}, {'pt': (4, 1)}]


def solve(m=(1, 2), pt=(10, 0)):
    v = pt[1] - Fraction(*m) * pt[0]
    return int(v) if v.denominator == 1 else float(v)


def check(m=(1, 2), pt=(10, 0)):
    for i in range(-400, 401):
        k = Fraction(i, 2)
        if Fraction(*m) * pt[0] + k == pt[1]:
            return int(k) if k.denominator == 1 else float(k)
    return None
