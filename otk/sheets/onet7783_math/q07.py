"""ข้อ 7 — a = −1/2, and f(−3) = 5.5, not 9/2.

The answer lists the points off the graph by number. ``check`` compares slopes from (2, 3)."""
from fractions import Fraction

POINTS = ((-1, Fraction(9, 2)), (1, Fraction(7, 2)), (-2, 5), (3, Fraction(5, 2)), (-3, Fraction(9, 2)))
PARAMS = {'at': 2, 'value': 3}
ANSWER = '5'
VARIANTS = [{'at': -1, 'value': (9, 2)}, {'at': -3, 'value': (9, 2)}, {'value': 5}]


def solve(at=2, value=3):
    v = Fraction(*value) if isinstance(value, tuple) else Fraction(value)
    a = (v - 4) / at
    return ', '.join(str(i) for i, (x, y) in enumerate(POINTS, 1) if a * x + 4 != y)


def check(at=2, value=3):
    v = Fraction(*value) if isinstance(value, tuple) else Fraction(value)
    # (x, y) lies on the line through (0, 4) and (at, v) when the cross product is 0
    return ', '.join(str(i) for i, (x, y) in enumerate(POINTS, 1) if (y - 4) * at - (v - 4) * x)
