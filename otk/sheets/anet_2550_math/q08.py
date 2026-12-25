"""ข้อ 8 — the focus is (2, 2) and the directrix y = −2, which cuts x² + y² = 8 at (±2, −2). R is 4 above the directrix: ½·4·4 = 8.

``d`` is the 4. ``check`` finds R on the parabola by bisection."""
import math

PARAMS = {'d': 4}
ANSWER = 8
VARIANTS = [{'d': 5}, {'d': 3}, {'d': 10}]


def solve(d):
    return 2 * d


def check(d):
    on = lambda x: (x, (x - 2) ** 2 / 8)
    lo, hi = 2.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.dist(on(x), (2, 2)) < d else (lo, x)
    R = on(lo)
    half = math.sqrt(8 - 4)
    P, Q = (-half, -2), (half, -2)
    return abs((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])) / 2
