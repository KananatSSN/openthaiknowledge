"""ข้อ 35 — 15 − 7 = 8 of 20.

``check`` lists the class of each pupil."""
from fractions import Fraction as F

PARAMS = {'cum': (3, 7, 15, 18, 20)}
ANSWER = 0.4
VARIANTS = [{'cum': (3, 7, 12, 18, 20)}, {'cum': (3, 9, 15, 18, 24)}]


def solve(cum=(3, 7, 15, 18, 20)):
    return F(cum[2] - cum[1], cum[-1])


def check(cum=(3, 7, 15, 18, 20)):
    pupils = [sum(k >= c for c in cum) for k in range(cum[-1])]
    return F(pupils.count(2), len(pupils))
