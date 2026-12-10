"""ข้อ 4 — a 5,500-baht table priced for 12% profit is 6,160 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 5500, 'p': 12}
ANSWER = 6160
VARIANTS = [{'p': 20}, {'base': 6500}, {'base': 4800, 'p': 15}]


def solve(base=5500, p=12):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=5500, p=12):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
