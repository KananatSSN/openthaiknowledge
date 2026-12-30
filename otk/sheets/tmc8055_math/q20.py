"""ข้อ 20 — Triangles ABC and CDE are congruent, ∠ACB = ∠DCE = 70° and AC = CE, so x = (180° − 110°)/2 = 35°.

``check`` uses coordinates; top is the angle of 40°."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'top': 40}
ANSWER = 35
TOL = 1e-6
VARIANTS = [{'top': 50}]


def solve(top=40):
    base = (180 - top) / 2
    return (180 - (180 - base)) / 2


def check(top=40):
    t = radians(top)
    ax, ay = cos(t), sin(t)                                 # B(0, 0), C(1, 0), E(1 + CE, 0)
    ce = 2 * sin(t / 2)
    to_c, to_e = atan2(-ay, 1 - ax), atan2(-ay, 1 + ce - ax)
    return degrees(to_e - to_c)

