"""ข้อ 26 — ∠APC = 60°, so the foot D of A on CP has PD = AP/2 = PB; then DB = DC and DB = DA, and ∠BAC = 30° + 45°.

``check`` uses coordinates; k is AP : BP."""
from cmath import phase
from math import acos, cos, degrees, radians, sin, sqrt, tan

PARAMS = {'k': 2}
ANSWER = 75
VARIANTS = [{'k': 1}]


def solve(k=2):
    # law of sines in PBC and coordinates of A along the ray from P
    pc = sin(radians(45)) / sin(radians(15))
    ac = sqrt(k * k + pc * pc - 2 * k * pc * cos(radians(60)))
    return round(degrees(acos((k * k + ac * ac - pc * pc) / (2 * k * ac))), 6)


def check(k=2):
    P = 1 + 1j                              # B = 0, BC along the x axis
    C = 1 + 1 / tan(radians(15)) + 0j
    A = (k + 1) * P
    return round(degrees(abs(phase((0 - A) / (C - A)))), 6)

