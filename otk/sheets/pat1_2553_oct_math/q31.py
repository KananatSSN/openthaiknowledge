"""ข้อ 31 — arctan 5 − arctan 3 = arctan ⅛, and (⅛ + 7/9)/(1 − 7/72) = 1. The two arcsines add to 90°, so the bottom is 1.

7/9 is ``t``. ``check`` evaluates the printed expression."""
import math
from fractions import Fraction

PARAMS = {'t': Fraction(7, 9)}
ANSWER = 1
VARIANTS = [{'t': Fraction(1, 2)}, {'t': 0}, {'t': 3}]


def solve(t):
    e = Fraction(1, 8)
    return (e + t) / (1 - e * t)


def check(t):
    top = math.tan(math.atan(5) - math.atan(3) + math.atan(t))
    return top / math.sin(math.asin(5 / 13) + math.asin(12 / 13))
