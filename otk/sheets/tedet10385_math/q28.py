"""ข้อ 28 — Reflecting N in the base gives √(18² + 6² + 36²) = √1656 ≈ 40.7.

``check`` searches the point P; s is the edge 18."""
from fractions import Fraction
from math import dist, sqrt

PARAMS = {'s': 18}
ANSWER = 41
VARIANTS = [{'s': 24}]


def solve(s=18):
    return round(sqrt(s * s + Fraction(s, 3) ** 2 + 4 * s * s))


def check(s=18):
    way = lambda x, y: dist((x, y, 0), (0, s / 3, s)) + dist((x, y, 0), (s, 2 * s / 3, s))
    x = y = s / 5
    step = s / 5
    while step > 1e-7:
        nx, ny = min(((x + a * step, y + b * step) for a in (-1, 0, 1) for b in (-1, 0, 1)), key=lambda p: way(*p))
        if (nx, ny) == (x, y):
            step /= 2
        x, y = nx, ny
    return round(way(x, y))

