"""ข้อ 4 — 2 · 5 · 10 · 8.

``check`` lays the painted strips side by side; r is the 5 cm."""
from math import pi

PARAMS = {'r': 5}
ANSWER = 800
VARIANTS = [{'r': 3}]


def solve(r=5):
    return 2 * r * 10 * 8


def check(r=5):
    way = 8 * (2 * pi * r)
    return round(way * 10 / pi, 9)

