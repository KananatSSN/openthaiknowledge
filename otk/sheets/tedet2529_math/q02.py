"""ข้อ 2 — 6 + (−5).

``check`` lists the integers; t is the 37 in 37/6."""
from fractions import Fraction
from math import ceil, floor

PARAMS = {'t': 37}
ANSWER = 1
VARIANTS = [{'t': 43}]


def solve(t=37):
    return ceil(Fraction(t, 6)) - 1 + floor(Fraction(-22, 4)) + 1


def check(t=37):
    n = [k for k in range(-50, 51) if -22 < 4 * k and 6 * k < t]
    return n[0] + n[-1]

