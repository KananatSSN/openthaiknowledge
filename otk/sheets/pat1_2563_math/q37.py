"""ข้อ 37 — cos A = −3/5 and sin A = 4/5, so the quotient is (4 − 3/4)/(1 − 15/16) = 52.

sec A = −c/a for the right triangle (a, b, c), and ``k`` is the 5 of 5 sin A. ``check`` evaluates at the angle itself."""
import math
from fractions import Fraction

PARAMS = {'tri': (3, 4, 5), 'k': 5}
ANSWER = 52
VARIANTS = [{'k': 10}, {'tri': (5, 12, 13)}, {'tri': (8, 15, 17), 'k': 17}]


def solve(tri, k):
    a, b, c = tri
    cot = Fraction(-a, b)
    return (k * Fraction(b, c) + cot) / (1 + cot * Fraction(c, b))


def check(tri, k):
    A = math.acos(-tri[0] / tri[2])
    assert math.sin(A) > 0
    return (k * math.sin(A) + 1 / math.tan(A)) / (1 + 1 / math.tan(A) / math.sin(A))
