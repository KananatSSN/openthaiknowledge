"""ข้อ 3 — a 3,400-baht heater sold at 35% profit fetches 4,590 baht (option 2).

The answer is the new price after the percentage change. ``check`` builds the change hundredth by hundredth, then applies it."""

from fractions import Fraction

PARAMS = {'base': 3400, 'p': 35}
ANSWER = 4590
VARIANTS = [{'p': 25}, {'base': 4200}, {'base': 2600, 'p': 15}]


def solve(base=3400, p=35):
    v = Fraction(base * (100 + p), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(base=3400, p=35):
    cut = Fraction(0)
    for _ in range(p):
        cut += Fraction(base, 100)
    v = base + cut
    return int(v) if v.denominator == 1 else float(v)
