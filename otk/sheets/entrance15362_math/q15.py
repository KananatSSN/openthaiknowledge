"""ข้อ 15 — H is (y + 3)²/4 − (x − 2)²/12 = 1 with foci 4 above and below (2, −3); E has half-axes 4 and 2; put y = 0.

``check`` finds the crossings by adding distances to the foci of E."""
from math import hypot, sqrt

PARAMS = {'k': 44}
ANSWER = 2.6457513110645907
VARIANTS = [{'k': 20}, {'k': -4}]


def solve(k=44):
    m = 108 - 16 - k                    # 12(y + 3)² − 4(x − 2)² = m
    c2 = m / 12 + m / 4
    return 2 * 2 * sqrt(1 - 9 / c2)


def check(k=44):
    # on x = 2 the curve is 12y² + 72y + 16 + k = 0, half the gap between its two y's is a
    a = sqrt(72 * 72 - 48 * (16 + k)) / 24
    v = hypot(a, a * sqrt(3))           # asymptotes 12Y² = 4X² give b = a√3
    f = sqrt(v * v - 4)
    lo, hi = 2.0, 4.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if hypot(x - 2, 3 + f) + hypot(x - 2, 3 - f) < 2 * v else (lo, x)
    return 2 * (lo - 2)
