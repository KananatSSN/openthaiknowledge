"""ข้อ 1.29 — 1.2 × 0.98 = 1.176: a 17.6% profit.

The answer is the profit percentage. ``check`` uses a cost of 1000."""

from fractions import Fraction

PARAMS = {'up': 20, 'off': 2}
ANSWER = 17.6
VARIANTS = [{'off': 5}, {'up': 25}, {'up': 30, 'off': 10}]
TOL = 1e-9


def solve(up=20, off=2):
    return float(Fraction((100 + up) * (100 - off), 100) - 100)


def check(up=20, off=2):
    cost = 1000.0
    sale = cost * (1 + up / 100) * (1 - off / 100)
    return round(100 * (sale - cost) / cost, 9)
