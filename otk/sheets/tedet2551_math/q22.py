"""ข้อ 22 — 180 − n must be a multiple of 81: 162.

``check`` reduces the fractions one after another; a is the 180."""
from fractions import Fraction

PARAMS = {'a': 180}
ANSWER = 18
VARIANTS = [{'a': 200}]


def solve(a=180):
    return a - (a - 1) // 81 * 81


def check(a=180):
    return next(n for n in range(1, a) if Fraction(a - n, 189).numerator % 3 == 0)

