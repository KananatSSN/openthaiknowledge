"""ข้อ 56 — cos A · tan A = sin A, so the value is 5/13 + 1 = 18/13.

sin A = p/q. ``check`` goes through the angle."""
import math
from fractions import Fraction

PARAMS = {'p': 5, 'q': 13}
ANSWER = Fraction(18, 13)
VARIANTS = [{'p': 3, 'q': 5}, {'p': 8, 'q': 17}, {'p': 1, 'q': 4}]


def solve(p=5, q=13):
    return Fraction(p + q, q)


def check(p=5, q=13):
    angle = math.asin(p / q)
    return math.cos(angle) * math.tan(angle) + 1
