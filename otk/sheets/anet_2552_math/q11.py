"""ข้อ 11 — u and v are perpendicular, and tan of half the angle is |v|/|u| = 1/√3: 60°.

``r2`` is (|v|/|u|)². The answer is in degrees. ``check`` uses coordinates."""
import math
from fractions import Fraction

PARAMS = {'r2': Fraction(1, 3)}
ANSWER = 60
VARIANTS = [{'r2': 1}, {'r2': 3}, {'r2': Fraction(1, 4)}]


def solve(r2):
    return math.degrees(2 * math.atan(math.sqrt(r2)))


def check(r2):
    u, v = (3.0, 4.0), (-4 * math.sqrt(r2), 3 * math.sqrt(r2))
    p, q = (u[0] + v[0], u[1] + v[1]), (u[0] - v[0], u[1] - v[1])
    assert abs(math.hypot(*p) - math.hypot(*q)) < 1e-9
    return math.degrees(math.acos((p[0] * q[0] + p[1] * q[1]) / (math.hypot(*p) * math.hypot(*q))))
