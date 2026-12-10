"""ข้อ 2 — 75% of 468 trees are sold, so 117 are left (option 2). The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 468, 'p': 75}
ANSWER = 117
VARIANTS = [{'p': 25}, {'base': 520}, {'base': 360, 'p': 40}]


def solve(base=468, p=75):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=468, p=75):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
