"""ข้อ 4 — tan(arctan ⅛ − arctan ⅔) = −½, so twice the angle has sine 2(−½)/(1 + ¼) = −4/5: the value is −arcsin(4/5).

``check`` evaluates in floating point."""
import math
from fractions import Fraction

PARAMS = {'p': Fraction(1, 8), 'q': Fraction(2, 3)}
ANSWER = -math.asin(4 / 5)
VARIANTS = [{'p': Fraction(2, 3), 'q': Fraction(1, 8)}, {'q': Fraction(1, 2)}, {'p': Fraction(1, 5), 'q': Fraction(3, 4)}]


def solve(p, q):
    t = (p - q) / (1 + p * q)
    assert abs(t) < 1
    return math.asin(2 * t / (1 + t * t))


def check(p, q):
    return 2 * (math.atan(p) - math.atan(q))
