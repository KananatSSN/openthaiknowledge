"""ข้อ 7 — −x² + 5x − 6 = −(x − 2)(x − 3), so a = 2, b = 3 and b − a = 1.

``check`` finds the zeros among halves of whole numbers."""
import math
from fractions import Fraction

PARAMS = {'p': 5, 'q': -6}
ANSWER = 1
VARIANTS = [{'p': 7}, {'q': 6}, {'p': 2, 'q': 15}]


def solve(p=5, q=-6):
    return math.sqrt(p * p + 4 * q)


def check(p=5, q=-6):
    a, b = [x for x in (Fraction(k, 2) for k in range(-100, 101)) if -x * x + p * x + q == 0]
    return b - a
