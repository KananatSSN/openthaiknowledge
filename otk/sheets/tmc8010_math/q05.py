"""ข้อ 5 — With the hexagon side s, T₁ has the side 2s: 4 + t² = 6 in triangles of side s, so t = √2 and the ratio is 2/√2 = √2.

``check`` computes the areas; k is the ratio of the perimeters of H and T₁."""
from math import sqrt

PARAMS = {'n': 6}
ANSWER = 2 ** 0.5
VARIANTS = [{'n': 12}]


def solve(n=6):
    # n = 12 takes two such hexagons as the sum of the areas
    return 2 / sqrt(n - 4)


def check(n=6):
    side = 1.0
    t1 = 6 * side / 3
    target = n * sqrt(3) / 4 * side ** 2 - sqrt(3) / 4 * t1 ** 2
    lo, hi = 0.0, 10.0
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if sqrt(3) / 4 * t * t < target else (lo, t)
    return t1 / lo
