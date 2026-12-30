"""ข้อ 14 — EC : BC = 4 : 10 leaves 6 parts for the 3 cm, so BC = 5 and the area is 25.

``check`` finds C on the line AD; ab is the 10."""
from fractions import Fraction

PARAMS = {'ab': 10}
ANSWER = 25
VARIANTS = [{'ab': 6}]


def solve(ab=10):
    bc = 3 * ab / (ab - 4)
    return ab * bc / 2


def check(ab=10):
    x, y = 0.0, Fraction(ab)                                   # from A down to the floor
    x = Fraction(ab) / (Fraction(ab - 4, 3))
    return float(x * y / 2)

