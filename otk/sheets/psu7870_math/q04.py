"""ข้อ 4 — doubling then halving leaves the money unchanged: neither profit nor loss (0%).

The answer is the overall percentage change. ``check`` follows 1000 baht through both years."""

from fractions import Fraction

PARAMS = {'p1': 100, 'p2': -50}
ANSWER = 0
VARIANTS = [{'p2': -25}, {'p1': 50}, {'p1': 20, 'p2': 20}]


def solve(p1=100, p2=-50):
    v = ((1 + Fraction(p1, 100)) * (1 + Fraction(p2, 100)) - 1) * 100
    return int(v) if v.denominator == 1 else float(v)


def check(p1=100, p2=-50):
    m = Fraction(1000)
    m += m * p1 / 100
    m += m * p2 / 100
    v = (m - 1000) / 10
    return int(v) if v.denominator == 1 else float(v)
