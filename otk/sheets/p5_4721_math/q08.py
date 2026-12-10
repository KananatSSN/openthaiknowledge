"""ข้อ 8 — 60% of 375 coins are 50-satang coins, so 150 are one-baht coins (option 1). The answer is the rest after taking p% away.

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 375, 'p': 60}
ANSWER = 150
VARIANTS = [{'p': 40}, {'base': 450}, {'base': 600, 'p': 35}]


def solve(base=375, p=60):
    v = Fraction(base * (100 - p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=375, p=60):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base - cut
    return int(v) if v.denominator == 1 else float(v)
