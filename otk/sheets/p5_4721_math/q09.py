"""ข้อ 9 — 45% of 2,500 pupils are girls, so 1,375 are boys (option 4). The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 2500, 'p': 45}
ANSWER = 1375
VARIANTS = [{'p': 52}, {'base': 3200}, {'base': 1800, 'p': 35}]


def solve(base=2500, p=45):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=2500, p=45):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
