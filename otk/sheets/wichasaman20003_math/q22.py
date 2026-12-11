"""ข้อ 22 — P₆₇ and P₃₃ sit 0.17 of the area either side of the mean: z = ±0.44 from the table, so 0.88σ = 11 and σ = 12.5.

The answer is σ. ``solve`` reads z from the printed table; ``check`` inverts the normal CDF by bisection
(rounding z to two places, as the table does)."""

import math
from fractions import Fraction

TABLE = ((Fraction(17, 100), Fraction(66, 1000)), (Fraction(33, 100), Fraction(13, 100)),
         (Fraction(44, 100), Fraction(17, 100)), (Fraction(67, 100), Fraction(25, 100)))
PARAMS = {'p_hi': 67, 'gap': 11}
ANSWER = Fraction(25, 2)
VARIANTS = [{'gap': 22}, {'p_hi': 75, 'gap': 20}, {'p_hi': 63, 'gap': 6}]


def solve(p_hi=67, gap=11):
    area = Fraction(p_hi - 50, 100)
    z = next(z for z, a in TABLE if a == area)
    return gap / (2 * z)


def check(p_hi=67, gap=11):
    cdf = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
    lo, hi = 0.0, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) < p_hi / 100 else (lo, mid)
    z = round(lo, 2)
    return gap / (2 * z)
