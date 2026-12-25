"""ข้อ 17 — 4/a² + 21/(4b²) = 1 with a² = b² + 9 gives a² = 16, b² = 7: (−4, 0) is on the ellipse.

``y2`` is the square of the second coordinate. The answer lists the points on the ellipse. ``check`` adds the distances to the foci."""
import math
from fractions import Fraction

PARAMS = {'y2': Fraction(21, 4)}
ANSWER = (1,)
VARIANTS = [{'y2': Fraction(46, 3)}, {'y2': Fraction(875, 86)}, {'y2': 24}]


def solve(y2):
    # b⁴ + (5 − y²)b² − 9y² = 0
    p = 5 - y2
    b2 = (-p + math.sqrt(p * p + 36 * y2)) / 2
    points = ((16, 0), (0, 12.5), (36, 0), (0, 18))
    return tuple(i for i, (x, y) in enumerate(points, 1) if abs(x / (b2 + 9) + y / b2 - 1) < 1e-9)


def check(y2):
    both = lambda P: math.dist(P, (3, 0)) + math.dist(P, (-3, 0))
    points = ((-4, 0), (0, 5 * math.sqrt(2) / 2), (6, 0), (0, -3 * math.sqrt(2)))
    return tuple(i for i, P in enumerate(points, 1) if abs(both(P) - both((2, math.sqrt(y2)))) < 1e-9)
