"""ข้อ 29 — (√12 + √11)⁴ + (√12 − √11)⁴ = 46² − 2 = 2114 and the second part is between 0 and 1: 2114.

``check`` computes with 60 digits; n is the 12, with n − 1 for the 11."""
from fractions import Fraction
from math import ceil, isqrt

PARAMS = {'n': 12}
ANSWER = 2114
VARIANTS = [{'n': 7}]


def solve(n=12):
    return (2 * (2 * n - 1)) ** 2 - 2


def check(n=12):
    s = 10 ** 60
    a, b = Fraction(isqrt(n * s * s), s), Fraction(isqrt((n - 1) * s * s), s)
    return ceil(1 / (a - b) ** 4)
