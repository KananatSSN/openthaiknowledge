"""ข้อ 12 — 2/3 for every n: 10 · 2 + 3.

``check`` computes with a number of balls; m is the 10."""
from fractions import Fraction

PARAMS = {'m': 10}
ANSWER = 23
VARIANTS = [{'m': 5}]


def solve(m=10):
    return 2 * m + 3


def check(m=10):
    out = set()
    for n in (1, 2, 7):
        f = Fraction(4, 3) * n / (2 * n)
        out.add(m * f.numerator + f.denominator)
    return out.pop() if len(out) == 1 else None

