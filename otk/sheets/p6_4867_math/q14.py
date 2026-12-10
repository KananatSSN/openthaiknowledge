"""ข้อ 14 — 125% of the cost is 7500, so the cost is 6000 (option 3).

The answer is the cost for sale price s and profit p%. ``check`` tries costs."""

from fractions import Fraction

PARAMS = {'s': 7500, 'p': 25}
ANSWER = 6000
VARIANTS = [{'p': 50}, {'s': 6000, 'p': 20}, {'s': 4400, 'p': 10}]


def solve(s=7500, p=25):
    v = Fraction(100 * s, 100 + p)
    return int(v) if v.denominator == 1 else float(v)


def check(s=7500, p=25):
    for c in range(1, 100000):
        if c * (100 + p) == 100 * s:
            return c
    return None
