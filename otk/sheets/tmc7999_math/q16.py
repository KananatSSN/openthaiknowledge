"""ข้อ 16 — The distances add up to the height 12, so the area is 12²/√3 = 48√3.

``check`` adds the three triangles with the vertex P; d holds the distances and the answer is the area divided by √3."""
from math import sqrt

PARAMS = {'d': (3, 4, 5)}
ANSWER = 48
TOL = 1e-6
VARIANTS = [{'d': (1, 2, 3)}]


def solve(d=(3, 4, 5)):
    return sum(d) ** 2 / 3


def check(d=(3, 4, 5)):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        side = (lo + hi) / 2
        lo, hi = (side, hi) if side * side * sqrt(3) / 4 < sum(side * h / 2 for h in d) else (lo, side)
    return lo * lo / 4

