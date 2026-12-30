"""ข้อ 5 — u · v = 0, so (1) and (3) hold, and 5u + 2v = 29i: all three.

``check`` computes with components; t is the j-component of v."""
from math import acos, degrees, hypot

PARAMS = {'t': 5}
ANSWER = 3
VARIANTS = [{'t': 4}]


def solve(t=5):
    return 3 if t == 5 else 0


def check(t=5):
    u, v = (5, -2), (2, t)
    one = abs(hypot(u[0] + v[0], u[1] + v[1]) - hypot(u[0] - v[0], u[1] - v[1])) < 1e-9
    two = (5 * u[0] + 2 * v[0], 5 * u[1] + 2 * v[1]) == (29, 0)
    three = abs(degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v))) - 90) < 1e-9
    return one + two + three
