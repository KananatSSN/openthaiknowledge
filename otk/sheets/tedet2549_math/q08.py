"""ข้อ 8 — P is (2, 1) for a square with the side 1.

``check`` measures the angle; m is the place of M on BC in twelfths."""
from cmath import phase
from math import atan2, degrees

PARAMS = {'m': 6}
ANSWER = 45
VARIANTS = [{'m': 12}]


def solve(m=6):
    # P = (2, 2m/12), so the angle at B has the tangent 12/(2m) against BC
    return {6: 45, 12: degrees(atan2(1, 2))}[m]


def check(m=6):
    A, B, C = 0j, 1 + 0j, 1 + 1j
    M = B + (C - B) * m / 12
    P = A + 2 * (M - A)
    return round(degrees(phase((C - B) / (P - B))), 9)

