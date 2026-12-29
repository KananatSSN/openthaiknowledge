"""ข้อ 6 — The product of the roots is −6/4 = −3/2, so the other root is (−3/2)/(3/4) = −2.

``check`` finds b from the known root and uses the quadratic formula."""
from fractions import Fraction
import math

PARAMS = {'a': 4, 'c': -6, 'root': Fraction(3, 4)}
ANSWER = -2
VARIANTS = [{'root': Fraction(1, 2)}, {'c': 9}]


def solve(a=4, c=-6, root=Fraction(3, 4)):
    return float(Fraction(c, a) / root)


def check(a=4, c=-6, root=Fraction(3, 4)):
    b = -(a * root ** 2 + c) / root
    d = math.sqrt(b * b - 4 * a * c)
    return max(((-float(b) + s * d) / (2 * a) for s in (1, -1)), key=lambda x: abs(x - float(root)))
