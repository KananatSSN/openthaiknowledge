"""ข้อ 27 — AB = 5 and AC = 8, and A is 3/2 right of D: 8 · 3/2.

``check`` adds thin strips; d is the 89."""
from fractions import Fraction
from math import isqrt, sqrt

PARAMS = {'d': 89}
ANSWER = 12
TOL = 1e-05
VARIANTS = [{'d': 61}]


def solve(d=89):
    h = isqrt(d - 25)
    return h * sqrt(h - Fraction(23, 4))


def check(d=89):
    h = next(h for h in range(1, 60) if h * h + 25 == d)
    lo, hi = -2.0, 9.0
    for _ in range(100):                     # C lies 23/4 under the x axis
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x + 2) ** 2 - h < -5.75 else (lo, x)
    n = 1000
    w = (lo + 2) / n
    return round(sum(((k * w) ** 2 - ((k * w) ** 2 - h)) * w for k in range(n)), 6)

