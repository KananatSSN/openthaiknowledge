"""ข้อ 7 — k² + k + 1 for k = 2, 3, 4, 5: arccot(k² + k + 1) = arctan 1/k − arctan 1/(k + 1). The sum is arctan ½ − arctan ⅙, with the tangent 4/13.

The last k is ``m``. ``check`` adds the angles."""
import math
from fractions import Fraction

PARAMS = {'m': 5}
ANSWER = Fraction(13, 4)
VARIANTS = [{'m': 3}, {'m': 4}, {'m': 10}]


def solve(m):
    a, b = Fraction(1, 2), Fraction(1, m + 1)
    return (1 + a * b) / (a - b)


def check(m):
    return 1 / math.tan(math.fsum(math.atan2(1, k * k + k + 1) for k in range(2, m + 1)))
