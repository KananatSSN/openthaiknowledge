"""ข้อ 16 — the radius to x = 1 has the slope −√3, so the point is (1, 1 + √3) and r² = 1 + 3 = 4. (0, 1) is on the circle.

``m2`` is the square of the slope. The answer lists the points on the circle. ``check`` uses distances."""
import math
from fractions import Fraction

PARAMS = {'m2': Fraction(1, 3)}
ANSWER = (1,)
VARIANTS = [{'m2': Fraction(1, 4)}, {'m2': 1}, {'m2': Fraction(1, 2)}]
POINTS = ((0, 1), (0, 2), (1, 0), (3, 0))


def solve(m2):
    r2 = 1 + 1 / Fraction(m2)
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if (x - 2) ** 2 + (y - 1) ** 2 == r2)


def check(m2):
    m = math.sqrt(m2)
    # the tangent through (1, y) is at the distance r from the centre, and so is the point itself
    gap = lambda y: math.hypot(1, y - 1) - abs(m * (2 - 1) + y - 1) / math.hypot(m, 1)
    y = min((1 + k / 100000 for k in range(1, 400001)), key=lambda v: abs(gap(v)))
    return tuple(i for i, p in enumerate(POINTS, 1) if abs(math.dist(p, (2, 1)) - math.dist((1, y), (2, 1))) < 1e-4)
