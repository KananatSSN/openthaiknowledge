"""ข้อ 36 — sin(2 arctan ⅔) = (4/3)/(13/9) = 12/13 and tan²(arccos ⅔) = 9/4 − 1 = 5/4: 12 + 5 = 17.

The form is k sin(2 arctan t) + m tan²(arccos c). ``check`` evaluates in floating point."""
import math
from fractions import Fraction

PARAMS = {'k': 13, 't': Fraction(2, 3), 'm': 4, 'c': Fraction(2, 3)}
ANSWER = 17
VARIANTS = [{'t': Fraction(3, 2)}, {'k': 5, 't': Fraction(1, 2)}, {'c': Fraction(1, 3), 'm': 1}]


def solve(k, t, m, c):
    return k * 2 * t / (1 + t * t) + m * (1 / (c * c) - 1)


def check(k, t, m, c):
    return k * math.sin(2 * math.atan(t)) + m * math.tan(math.acos(c)) ** 2
