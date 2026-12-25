"""ข้อ 5 — f(f(x)) = x, because the 2560 and −2560 have the sum 0; so the value is g(650) = √625 = 25.

``x`` is the 650. ``check`` works f out four times in fractions."""
import math
from fractions import Fraction

PARAMS = {'x': 650}
ANSWER = 25
VARIANTS = [{'x': 26}, {'x': 34}, {'x': 125}]


def solve(x):
    return math.sqrt(x - 25)


def check(x):
    x = Fraction(x)
    for _ in range(4):
        x = (2560 * x + 2017) / (2017 * x - 2560)
    return math.sqrt(x - 25)
