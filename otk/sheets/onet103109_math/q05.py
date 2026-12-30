"""ข้อ 5 — Two right triangles with the area 6 and the sides 12 · 10: 132.

``check`` uses Heron's formula and the three rectangles; h is the height."""
from math import sqrt

PARAMS = {'h': 10}
ANSWER = 132
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 12 + 12 * h


def check(h=10):
    s = 6
    return 2 * sqrt(s * (s - 3) * (s - 4) * (s - 5)) + 3 * h + 4 * h + 5 * h

