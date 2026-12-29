"""ข้อ 25 — Nine bars pass 200 mm (days 5, 7, 8, 14, 15, 18, 20, 27 and 28): 9/30 = 0.3.

The heights are read off the scale of the chart; none lies near 200. ``check`` sorts them."""
from bisect import bisect_right
from fractions import Fraction

RAIN = (195, 196, 190, 197, 208, 198, 209, 212, 195, 192, 195, 199, 195, 205, 207, 198, 195, 210, 190, 213, 197, 197,
        195, 191, 195, 193, 207, 213, 195, 199)
PARAMS = {'over': 200}
ANSWER = 0.3
VARIANTS = [{'over': 209}, {'over': 194}, {'over': 206}]


def solve(over=200):
    return Fraction(sum(r > over for r in RAIN), len(RAIN))


def check(over=200):
    return 1 - Fraction(bisect_right(sorted(RAIN), over), len(RAIN))
