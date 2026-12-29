"""ข้อ 10 — tan = −½, so tan 2θ = −1/(1 − ¼).

``check`` evaluates the angle."""
from fractions import Fraction as F
from math import asin, sqrt, tan

PARAMS = {'n': 5, 'sign': -1}                   # sin⁻¹(sign/√n)
ANSWER = F(-4, 3)
VARIANTS = [{'sign': 1}, {'n': 10}]


def solve(n=5, sign=-1):
    t = F(sign, round(sqrt(n - 1)))
    return 2 * t / (1 - t * t)


def check(n=5, sign=-1):
    return tan(2 * asin(sign / sqrt(n)))
