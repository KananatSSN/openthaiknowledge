"""ข้อ 14 — 5,200 baht lent at 15% comes back as 5,980 baht (option 1).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 5200, 'p': 15}
ANSWER = 5980
VARIANTS = [{'p': 12}, {'base': 6400}, {'base': 3800, 'p': 20}]


def solve(base=5200, p=15):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=5200, p=15):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
