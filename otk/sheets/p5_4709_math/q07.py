"""ข้อ 7 — 65% of 900 staff are men, so 35% (315) are women (option 2). The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 900, 'p': 65}
ANSWER = 315
VARIANTS = [{'p': 55}, {'base': 1200}, {'base': 700, 'p': 40}]


def solve(base=900, p=65):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=900, p=65):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
