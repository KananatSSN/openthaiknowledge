"""ข้อ 11 — the unit vectors (−7, −24)/25 and (3, −4)/5 add to (8, −44)/25, so a/b = −2/11.

``R`` is the third point. ``check`` halves the angle between the two directions."""
import math
from fractions import Fraction

PARAMS = {'R': (1, -7)}
ANSWER = Fraction(-2, 11)
VARIANTS = [{'R': (-5, 9)}, {'R': (4, 0)}, {'R': (0, 5)}]


def solve(R):
    u, v = (-7, -24), (R[0] + 8, R[1] - 5)
    s = math.hypot(*v)
    return (u[0] / 25 + v[0] / s) / (u[1] / 25 + v[1] / s)


def check(R):
    p, q = math.atan2(-19 - 5, -15 + 8), math.atan2(R[1] - 5, R[0] + 8)
    turn = (q - p + math.pi) % (2 * math.pi) - math.pi
    t = p + turn / 2
    return math.cos(t) / math.sin(t)
