"""ข้อ 7 — The tangents are 12/5 and 3/4, so the tangent of the sum is (63/20)/(−16/20) = −63/16.

``check`` evaluates the angles."""
import math
from fractions import Fraction

PARAMS = {'cos': (5, 13), 'sin': (3, 5)}
ANSWER = Fraction(-63, 16)
VARIANTS = [{'cos': (8, 17)}, {'sin': (4, 5)}, {'cos': (7, 25), 'sin': (5, 13)}]


def solve(cos=(5, 13), sin=(3, 5)):
    s = Fraction(math.isqrt(cos[1] ** 2 - cos[0] ** 2), cos[0])
    t = Fraction(sin[0], math.isqrt(sin[1] ** 2 - sin[0] ** 2))
    return (s + t) / (1 - s * t)


def check(cos=(5, 13), sin=(3, 5)):
    return math.tan(math.acos(cos[0] / cos[1]) + math.asin(sin[0] / sin[1]))
