"""ข้อ 30 — 5500 × 1.2 × 1.1 = 7260 baht.

The answer is Fon's price. ``check`` adds each profit in turn."""

from fractions import Fraction

PARAMS = {'cost': 5500, 'p1': 20, 'p2': 10}
ANSWER = 7260
VARIANTS = [{'p2': 20}, {'cost': 6000}, {'p1': 15, 'p2': 5}]


def solve(cost=5500, p1=20, p2=10):
    v = Fraction(cost * (100 + p1) * (100 + p2), 10000)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=5500, p1=20, p2=10):
    a = cost + Fraction(cost * p1, 100)
    b = a + a * p2 / 100
    return int(b) if b.denominator == 1 else float(b)
