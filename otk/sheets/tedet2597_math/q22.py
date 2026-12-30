"""ข้อ 22 — The side is √5 − 2, so the area is 9 − 4√5.

``check`` finds the side by bisection; m is the 1 before x (y = −x² + mx)."""
from math import sqrt

PARAMS = {'m': 1}
ANSWER = 97
VARIANTS = [{'m': 11}]


def solve(m=1):
    # s*s + 4s = m*m
    d = 4 + m * m
    k = next(k for k in range(1, 99) if 5 * k * k == d)      # s = -2 + k root 5
    return (4 + 5 * k * k) ** 2 + (4 * k) ** 2


def check(m=1):
    lo, hi = 0.0, float(m)
    for _ in range(200):
        s = (lo + hi) / 2
        x = m / 2 + s / 2
        lo, hi = (s, hi) if m * x - x * x > s else (lo, s)
    return next(a * a + b * b for a in range(500) for b in range(-200, 0) if abs(a + b * sqrt(5) - s * s) < 1e-9)

