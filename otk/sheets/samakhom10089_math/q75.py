"""ข้อ 75 — Mean of the price relatives: (115 + 110 + 90 + 125)/4 = 110 and (120 + 120 + 100 + 140)/4 = 120.

``check`` works with exact fractions; m is the mango price of 2543."""
from fractions import Fraction

PARAMS = {'m': 28}
ANSWER = (110, 120)
VARIANTS = [{'m': 24}]


def solve(m=28):
    return (115 + 110 + 90 + 125) / 4, (120 + 120 + 100 + 5 * m) / 4


def check(m=28):
    prices = ((20, 23, 24), (40, 44, 48), (10, 9, 10), (20, 25, m))
    return tuple(float(sum(Fraction(p[k], p[0]) for p in prices) * 100 / len(prices)) for k in (1, 2))
