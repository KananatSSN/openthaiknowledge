"""ข้อ 7 — 2,200 m in 25 minutes of riding.

``check`` tries the speeds; r is the 12 minutes when the ride goes on."""
from fractions import Fraction

PARAMS = {'r': 12}
ANSWER = 616
VARIANTS = [{'r': 17}]


def solve(r=12):
    return Fraction(2200 * 7, 7 + 30 - r)


def check(r=12):
    for v in range(1, 20000):                   # tenths of a metre a minute
        if v * 7 + v * (30 - r) == 22000:
            return Fraction(7 * v, 10)
    return None

