"""ข้อ 6 — 90% of the tag must be 600 baht, so the tag is 666.67 ≈ 667 baht.

The answer is the tag to the nearest baht. ``check`` raises the tag baht by baht."""

from fractions import Fraction

PARAMS = {'cost': 500, 'off': 10, 'profit': 20}
ANSWER = 667
VARIANTS = [{'off': 20}, {'cost': 800}, {'profit': 35}]
NOTE = "The paper asks for the price 'about'; the exact tag is rounded to the nearest baht."


def solve(cost=500, off=10, profit=20):
    v = Fraction(cost * (100 + profit), 100 - off)
    return int(v + Fraction(1, 2))


def check(cost=500, off=10, profit=20):
    t = 0
    while t * (100 - off) / 100 < cost * (1 + profit / 100) - 1e-9:
        t += 1
    return t if t * (100 - off) - cost * (100 + profit) < cost * (100 + profit) - (t - 1) * (100 - off) else t - 1
