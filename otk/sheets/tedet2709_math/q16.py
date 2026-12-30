"""ข้อ 16 — Angle CED is 70° and is twice the angle at B.

``check`` measures the angle from the points; c is the angle ECD."""
import cmath
import math

PARAMS = {'c': 40}
ANSWER = 35
VARIANTS = [{'c': 60}]


def solve(c=40):
    return (180 - c) // 2 // 2


def check(c=40):
    pe = -1                                   # C is 0 and CE = 1
    pd = cmath.rect(1, math.pi - math.radians(c))
    pb = pe + (pe - pd) / abs(pe - pd)
    return round(abs(math.degrees(cmath.phase((pe - pb) / (0 - pb)))))

