"""ข้อ 10 — C(110, 3)/C(120, 3) = 10,791/14,042.

``check`` draws one fruit after another; bad is the number of substandard fruits."""
from fractions import Fraction
from math import comb

PARAMS = {'bad': 10}
ANSWER = 10791 / 14042
VARIANTS = [{'bad': 20}]


def solve(bad=10):
    return comb(120 - bad, 3) / comb(120, 3)


def check(bad=10):
    p = Fraction(1)
    for k in range(3):
        p *= Fraction(120 - bad - k, 120 - k)
    return float(p)
