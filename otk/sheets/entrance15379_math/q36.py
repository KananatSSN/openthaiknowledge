"""ข้อ 36 — the relatives add to 3.15, and the other two are 1 and 1.25, so a = 0.9 · 15,000.

``check`` tries prices in tens."""
from fractions import Fraction as F

PARAMS = {'index': 105, 'base': 15000}
ANSWER = 13500
VARIANTS = [{'index': 110}, {'base': 12000}]


def solve(index=105, base=15000):
    return base * (F(3 * index, 100) - 1 - F(5, 4))


def check(index=105, base=15000):
    return next(a for a in range(10, 50000, 10) if F(100, 3) * (F(a, base) + F(12000, 12000) + F(25000, 20000)) == index)
