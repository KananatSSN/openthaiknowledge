"""ข้อ 12 — 360 − 90 − 126 = 144 = 180 − 36.

``check`` tries the numbers of sides; a is the 126°."""
from fractions import Fraction

PARAMS = {'a': 126}
ANSWER = 10
VARIANTS = [{'a': 130}]


def solve(a=126):
    return Fraction(360, 180 - (360 - 90 - a))


def check(a=126):
    return next(n for n in range(3, 1000) if 180 * (n - 2) == n * (360 - 90 - a))

