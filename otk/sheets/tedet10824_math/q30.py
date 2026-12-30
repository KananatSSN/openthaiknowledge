"""ข้อ 30 — The procedure gives the square root.

``check`` carries out the procedure; n is the 1849."""
from fractions import Fraction
from math import isqrt

PARAMS = {'n': 1849}
ANSWER = 43
VARIANTS = [{'n': 2025}]


def solve(n=1849):
    return isqrt(n)


def check(n=1849):
    x, k = Fraction(n, 2), 1
    while x - k >= 0:
        x -= k
        k += 1
    return 2 * x if 2 * x == k else None
