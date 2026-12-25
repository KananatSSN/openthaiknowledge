"""ข้อ 11 — the foot of the perpendicular from (3, 1) to x − 2y = 6 is (4, −1); the circle touching the x axis has radius 1:
x² + y² − 8x + 2y + 16 = 0.

The line is x − 2y = k. The answer is (D, E, F) of x² + y² + Dx + Ey + F = 0. ``check`` finds the nearest point by
search."""
from fractions import Fraction

PARAMS = {'P': (3, 1), 'k': 6}
ANSWER = (-8, 2, 16)
TOL = 1e-5
VARIANTS = [{'k': 11}, {'P': (0, 4)}, {'P': (5, -1), 'k': 2}]


def solve(P, k):
    t = Fraction(k - P[0] + 2 * P[1], 5)
    a, b = P[0] + t, P[1] - 2 * t
    return -2 * a, -2 * b, a * a


def check(P, k):
    d = lambda y: (k + 2 * y - P[0]) ** 2 + (y - P[1]) ** 2
    lo, hi = -100.0, 100.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if d(p) < d(q) else (p, hi)
    b = (lo + hi) / 2
    a, r = k + 2 * b, abs(b)
    return -2 * a, -2 * b, a * a + b * b - r * r
