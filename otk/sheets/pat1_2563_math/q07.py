"""ข้อ 7 — tan(2 arctan ½) = 4/3 and tan(3π/4) = −1, so the value is (−1 + 4/3)/(1 + 4/3) = 1/7.

The angle 3π/4 is given in degrees and ½ is 1/n. ``check`` evaluates in floating point."""
import math
from fractions import Fraction

PARAMS = {'deg': 135, 'n': 2}
ANSWER = Fraction(1, 7)
VARIANTS = [{'n': 3}, {'deg': 45}, {'deg': 180, 'n': 5}]


def solve(deg, n):
    t = {45: 1, 135: -1, 180: 0}[deg]
    d = Fraction(2 * n, n * n - 1)
    return (t + d) / (1 - t * d)


def check(deg, n):
    return math.tan(math.radians(deg) + 2 * math.atan(1 / n))
