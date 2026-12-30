"""ข้อ 30 — The triangles have 25√3 and the square 50 − 25√3.

``check`` finds the points with coordinates; s is the side."""
from math import sqrt

PARAMS = {'s': 5}
ANSWER = 50
VARIANTS = [{'s': 4}]


def solve(s=5):
    # in parts a + b√3: four triangles (0, s²), square (2s², −s²)
    whole, root = 0 + 2 * s * s, s * s - s * s
    return whole if root == 0 else None


def check(s=5):
    inner = sqrt(s * s - s * s / 4)              # the crossing point above the middle of a side
    diagonal = inner - (s - inner)
    return round(diagonal ** 2 / 2 + 4 * s * inner / 2, 9)
