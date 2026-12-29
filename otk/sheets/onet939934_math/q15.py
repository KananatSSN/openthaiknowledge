"""ข้อ 15 — BD = 12 sin 30° = 6 and DC = 8, so the area is 24.

``check`` uses Heron's formula in triangle BCD."""
from math import sqrt

PARAMS = {'ab': 12}
ANSWER = 24
VARIANTS = [{'ab': 10}]


def solve(ab=12):
    bd = ab / 2
    return bd * sqrt(100 - bd * bd) / 2


def check(ab=12):
    bd = sqrt(ab * ab - (ab * sqrt(3) / 2) ** 2)
    dc = sqrt(100 - bd * bd)
    s = (bd + dc + 10) / 2
    return sqrt(s * (s - bd) * (s - dc) * (s - 10))
