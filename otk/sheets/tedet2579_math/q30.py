"""ข้อ 30 — ∠CED = 80° and ∠BDE = 30°.

``check`` computes with coordinates; a is the 20°."""
from cmath import phase, rect
from math import atan2, cos, degrees, radians, sin

PARAMS = {'a': 20}
ANSWER = 50
VARIANTS = [{'a': 12}]


def solve(a=20):
    t = radians(a)
    bd, be = 0.5 / cos(t), 2 * sin(t / 2)
    bde = degrees(atan2(be * sin(t), bd - be * cos(t)))
    return round(135 - 1.25 * a - 2 * bde, 6)


def check(a=20):
    A = 0j
    B, C = rect(1, -radians(90 + a / 2)), rect(1, -radians(90 - a / 2))
    D = C * (0.5 / cos(radians(a)))              # AD = BD
    E = B + (A - B) * abs(C - B)                 # BE = BC and AB = 1

    def ang(p, v, r):
        return abs(degrees(phase((p - v) / (r - v))))
    return round(ang(C, E, D) - ang(B, D, E), 6)
