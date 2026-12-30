"""ข้อ 11 — The inner angle is 360 − 2 · 108 = 144°, so the hole has 10 sides.

``check`` lays the pentagons around until the ring closes; n is the number of sides 5."""
from fractions import Fraction
from cmath import rect
from math import radians

PARAMS = {'n': 5}
ANSWER = 10
VARIANTS = [{'n': 8}]


def solve(n=5):
    inside = 360 - 2 * Fraction(180 * (n - 2), n)
    return 360 / (180 - inside)


def check(n=5):
    turn = 180 - (360 - 2 * (180 - 360 / n))     # the hole turns by this at each corner
    p, way, k = 0j, 0.0, 0
    while k == 0 or abs(p) > 1e-9:
        p += rect(1, radians(way))
        way += turn
        k += 1
        if k > 100:
            return None
    return k

