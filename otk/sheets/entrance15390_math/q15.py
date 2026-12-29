"""ข้อ 15 — tan B = 1/3 and tan 2B = 3/4: (1/7 + 3/4)/(1 − 3/28) = 1.

``check`` evaluates the angles."""
from fractions import Fraction as F
from math import asin, atan, sqrt, tan

PARAMS = {'t': F(1, 7)}
ANSWER = 1
VARIANTS = [{'t': F(1, 2)}, {'t': F(1, 3)}]


def solve(t=F(1, 7)):
    return (t + F(3, 4)) / (1 - t * F(3, 4))


def check(t=F(1, 7)):
    return tan(atan(t) + 2 * asin(1 / sqrt(10)))
