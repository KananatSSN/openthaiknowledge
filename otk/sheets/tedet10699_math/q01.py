"""ข้อ 1 — From −5 to 7.

``check`` lists the integers; t is the 15 in 15/2."""
from fractions import Fraction
from math import floor

PARAMS = {'t': 15}
ANSWER = 13
VARIANTS = [{'t': 21}]


def solve(t=15):
    return floor(Fraction(t, 2)) - floor(Fraction(-17, 3))


def check(t=15):
    return sum(3 * n > -17 and 2 * n <= t for n in range(-100, 101))

