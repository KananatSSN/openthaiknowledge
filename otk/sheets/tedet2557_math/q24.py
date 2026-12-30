"""ข้อ 24 — 300 + 100(a − 1) = 500 + 50(a − 2) gives a = 4 and b = 600.

``check`` tries amounts of data; m is the monthly fee 500."""
from fractions import Fraction

PARAMS = {'m': 500}
ANSWER = 604
VARIANTS = [{'m': 550}]


def solve(m=500):
    a = Fraction(m - 100 - 200, 50)
    return a + 200 + 100 * a


def check(m=500):
    for k in range(4, 200):
        a = Fraction(k, 2)
        cost_a, cost_b = 300 + (a - 1) / 1 * 100, m + (a - 2) / 2 * 100
        if cost_a == cost_b:
            return a + cost_a
    return None

