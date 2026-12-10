"""ข้อ 15 — 60% girls leaves 40% boys: 40/100 × 1200 = 480 (option 2).

The answer is the number of boys. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` subtracts the girls."""

from fractions import Fraction

PARAMS = {'total': 1200, 'girls': 60}
ANSWER = 480
VARIANTS = [{'girls': 55}, {'total': 900}, {'total': 750, 'girls': 48}]
TOL = 1e-9


def solve(total=1200, girls=60):
    v = Fraction(total * (100 - girls), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(total=1200, girls=60):
    return total - total * girls / 100
