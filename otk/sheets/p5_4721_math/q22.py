"""ข้อ 22 — 55% of 80 books are novels, so 36 are non-fiction. The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 80, 'p': 55}
ANSWER = 36
VARIANTS = [{'p': 35}, {'base': 120}, {'base': 60, 'p': 45}]


def solve(base=80, p=55):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=80, p=55):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
