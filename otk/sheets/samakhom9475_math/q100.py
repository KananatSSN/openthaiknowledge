"""ข้อ 100 — The sum points along i + j with length 2 · 2 cos 60° = 2: √2 i + √2 j.

``check`` looks for the two vectors among whole-degree directions; L is their length."""
from math import acos, cos, degrees, radians, sin, sqrt

PARAMS = {'L': 2}
ANSWER = (2 ** 0.5, 2 ** 0.5)
VARIANTS = [{'L': 4}]


def solve(L=2):
    return L / sqrt(2), L / sqrt(2)


def check(L=2):
    found = []
    for d in range(360):
        x, y = L * cos(radians(d)), L * sin(radians(d))
        if abs(degrees(acos(max(-1, min(1, (x + y) / (L * sqrt(2)))))) - 60) < 1e-6:
            found.append((x, y))
    assert len(found) == 2
    return found[0][0] + found[1][0], found[0][1] + found[1][1]
