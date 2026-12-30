"""ข้อ 25 — Sa had 5/3 of the price, so it was 720; Min had 4/3 of it.

``check`` tries the prices; m is the largest amount."""
from fractions import Fraction

PARAMS = {'m': 1200}
ANSWER = 960
VARIANTS = [{'m': 1500}]


def solve(m=1200):
    price = m * 3 // 5
    return price * 4 // 3


def check(m=1200):
    for price in range(1, m):
        had = [Fraction(price) / s for s in (Fraction(2, 3), Fraction(3, 4), Fraction(3, 5))]
        if max(had) == m:
            return min(had)

