"""ข้อ 10 — AE = 10, and the triangles ABE and ADC are similar: AC = 10 · 15/6 = 25.

``check`` uses the angle at A; dc is the 15."""
from math import atan2, hypot, sin

PARAMS = {'dc': 15}
ANSWER = 25
TOL = 1e-09
VARIANTS = [{'dc': 12}]


def solve(dc=15):
    return hypot(8, 6) * dc / 6


def check(dc=15):
    return dc / sin(atan2(6, 8))

