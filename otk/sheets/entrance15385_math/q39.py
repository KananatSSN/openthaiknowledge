"""ข้อ 39 — tan of the two angles together is (3/4 + 12/5)/(1 − 9/5) = −63/16, and tan x is its reciprocal.

``check`` evaluates the angles."""
from fractions import Fraction as F
from math import acos, asin, pi, tan

PARAMS = {'a': (3, 4), 'b': (5, 12)}            # legs: cos⁻¹(4/5) and sin⁻¹(12/13)
ANSWER = F(-16, 63)
VARIANTS = [{'b': (12, 5)}, {'a': (4, 3)}]


def solve(a=(3, 4), b=(5, 12)):
    s, t = F(a[0], a[1]), F(b[1], b[0])
    return (1 - s * t) / (s + t)


def check(a=(3, 4), b=(5, 12)):
    return tan(pi / 2 - acos(a[1] / (a[0] ** 2 + a[1] ** 2) ** 0.5) - asin(b[1] / (b[0] ** 2 + b[1] ** 2) ** 0.5))
