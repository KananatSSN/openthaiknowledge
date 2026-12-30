"""ข้อ 6 — ∠ADE = ∠EFB = ∠AGD = θ and 2θ + 45° = 180° give θ = 67.5°, AE = 1 + √2, BE = √2 and the area √2/2.

``check`` finds F by bisection with coordinates; side is the side of the square."""
from math import atan2, sqrt

PARAMS = {'side': 1}
ANSWER = 2 ** 0.5 / 2
VARIANTS = [{'side': 2}]


def solve(side=1):
    return side * side * sqrt(2) / 2


def check(side=1):
    # A = (0, 0), B = (1, 0), C = (1, 1), D = (0, 1), F = (1, f)
    lo, hi = 1e-9, 1 - 1e-9
    for _ in range(200):
        f = (lo + hi) / 2
        g = 1 / (2 - f)                                     # G = (g, g) on DF: y = 1 − (1 − f)x
        efb = atan2(1, 1 - f)                               # between FE and the vertical FB
        u, v = (-g, -g), (-g, 1 - g)
        agd = abs(atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]))
        lo, hi = (f, hi) if efb < agd else (lo, f)
    e = 1 / (1 - lo)
    return (e - 1) / 2 * side * side
