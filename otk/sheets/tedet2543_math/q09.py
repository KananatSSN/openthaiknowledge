"""ข้อ 9 — Two equal sides with 30° between them give 75° at the crossing.

``check`` measures the angle with coordinates; k is the number 3 of equal parts of the right angle."""
from fractions import Fraction
from math import acos, cos, degrees, hypot, pi, radians, sin

PARAMS = {'k': 3}
ANSWER = 75
TOL = 1e-06
VARIANTS = [{'k': 5}]


def solve(k=3):
    # the crossed creases are the first and the last one
    return (180 - Fraction(90 * (k - 2), k)) / 2


def check(k=3):
    t = radians(90 / k)
    # the line x + y = 1 meets the two creases
    p = [(cos(a) / (cos(a) + sin(a)), sin(a) / (cos(a) + sin(a))) for a in (t, pi / 2 - t)]
    (x1, y1), (x2, y2) = p
    u, v = (0 - x2, 1 - y2), (x2, y2)            # up to the left corner and outwards along the crease
    return round(degrees(acos((u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v)))), 6)

