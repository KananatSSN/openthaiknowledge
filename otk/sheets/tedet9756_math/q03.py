"""ข้อ 3 — Biomass falls from 18% to 6%, which leaves 29%.

``check`` tries the shares; f is the 9% of cars in 2565."""
from fractions import Fraction

PARAMS = {'f': 9}
ANSWER = 29
VARIANTS = [{'f': 3}]


def solve(f=9):
    before = 100 - (f + 4 + 5 + 3 + 3 + 3 + 21 + 1 + 33)
    return 100 - (7 + 7 + 5 + 8 + 7 + 5 + 25 + 1) - Fraction(before, 3)


def check(f=9):
    for now in range(100):
        if f + 4 + 3 * now + 5 + 3 + 3 + 3 + 21 + 1 + 33 == 100:
            return next(p for p in range(100) if 7 + 7 + now + 5 + 8 + 7 + 5 + 25 + 1 + p == 100)
    return None

