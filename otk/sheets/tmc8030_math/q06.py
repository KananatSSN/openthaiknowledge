"""ข้อ 6 — The height is 4r/3, so the surfaces are 2πr(r + 4r/3) = 14πr²/3 and 4πr²: 7/6.

``check`` finds the height by bisection; b is the number of balls melted."""
from math import pi

PARAMS = {'b': 1}
ANSWER = 7 / 6
VARIANTS = [{'b': 3}]


def solve(b=1):
    return (1 + 4 * b / 3) / 2


def check(b=1):
    r, lo, hi = 1.7, 0.0, 100.0
    for _ in range(200):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if pi * r * r * h < b * 4 * pi * r ** 3 / 3 else (lo, h)
    return (2 * pi * r * r + 2 * pi * r * lo) / (4 * pi * r * r)
