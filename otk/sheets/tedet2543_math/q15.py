"""ข้อ 15 — Together they ride 20/3 + 20/2 = 16⅔ rounds.

``check`` finds all times of meeting; t is the 20 minutes."""
from fractions import Fraction
from math import floor

PARAMS = {'t': 20}
ANSWER = 16
VARIANTS = [{'t': 30}]


def solve(t=20):
    return floor(Fraction(t, 3) + Fraction(t, 2))


def check(t=20):
    step = Fraction(1, 5)                        # minutes
    n, k = 0, 1
    while k * step <= t:
        n += (k * step / 3 + k * step / 2).denominator == 1
        k += 1
    return n

