"""ข้อ 14 — The triangles ABD and BCE are congruent: 8 − 3.

``check`` uses coordinates; c is the 8."""
from math import atan2, cos, sin

PARAMS = {'c': 8}
ANSWER = 5
VARIANTS = [{'c': 7}]


def solve(c=8):
    return c - 3


def check(c=8):
    # B = 0, A = s(0, 1), C = s(1, 0), the line has the direction (sin t, cos t)
    t = atan2(3, c)
    s = c / cos(t)
    assert abs(s * sin(t) - 3) < 1e-9
    return round(abs(s * cos(t) - s * sin(t)), 9)

