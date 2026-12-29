"""ข้อ 20 — 2/cos²x = 8 and the third quadrant give x = 4π/3: −√3/2 − 1/2 + 0.

``check`` finds x by halving."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'k': 8}
ANSWER = -1.3660254037844386
VARIANTS = [{'k': 4}, {'k': 10}]


def solve(k=8):
    c = -sqrt(2 / k)
    s = -sqrt(1 - c * c)
    t = s / c
    return s + 2 * c * c - 1 + (3 * t - t ** 3) / (1 - 3 * t * t)


def check(k=8):
    lo, hi = pi, 1.5 * pi - 1e-9
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 1 / (1 - sin(x)) + 1 / (1 + sin(x)) < k else (lo, x)
    return round(sin(lo) + cos(2 * lo) + tan(3 * lo), 12)
