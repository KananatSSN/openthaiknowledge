"""ข้อ 26 — The denominator x satisfies x = 1 + x/(2x + 1), so x = (1 + √3)/2 and 2020/x = 1478.7…

``check`` computes the fraction with 40 steps; n is the 2020."""
from fractions import Fraction
from math import isqrt

PARAMS = {'n': 2020}
ANSWER = 1478
VARIANTS = [{'n': 2563}]


def solve(n=2020):
    # 2n/(1 + √3) = n(√3 − 1)
    return isqrt(3 * n * n) - n


def check(n=2020):
    x = Fraction(1)
    for _ in range(40):
        x = 1 + 1 / (2 + 1 / x)
    return n // x
