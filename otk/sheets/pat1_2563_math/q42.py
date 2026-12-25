"""ข้อ 42 — (x − 1)²/4 − (y + 2)²/5 = 1 has foci (1 ± 3, −2); the circle on them is x² + y² − 2x + 4y − 4 = 0, and
4 + 16 + 16 = 36.

The hyperbola is px² − qy² + dx + ey = f. ``check`` finds the focal distance by making the difference of distances the same
at two points of the curve, then uses the diameter form of the circle."""
import math
from fractions import Fraction

PARAMS = {'p': 5, 'q': 4, 'd': -10, 'e': -16, 'f': 31}
ANSWER = 36
TOL = 1e-7
VARIANTS = [{'f': 51}, {'p': 1, 'q': 3, 'd': 0, 'e': -6, 'f': 6}, {'p': 9, 'q': 16, 'd': -36, 'e': 32, 'f': 124}]


def solve(p, q, d, e, f):
    h, k = Fraction(-d, 2 * p), Fraction(e, 2 * q)
    r = f + p * h * h - q * k * k
    c2 = r / p + r / q
    return (2 * h) ** 2 + (2 * k) ** 2 + (h * h + k * k - c2) ** 2


def check(p, q, d, e, f):
    h, k = -d / (2 * p), e / (2 * q)

    def right(y):                                        # the point of the right branch at height y
        rest = f + q * y * y - e * y
        return (-d + math.sqrt(d * d + 4 * p * rest)) / (2 * p), y
    P, Q = right(k), right(k + 7)
    split = lambda T, c: math.dist(T, (h - c, k)) - math.dist(T, (h + c, k))
    lo, hi = P[0] - h, 1e3
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if split(Q, c) < split(P, c) else (lo, c)
    x1, x2 = h - lo, h + lo                              # (x − x₁)(x − x₂) + (y − k)² = 0
    return (x1 + x2) ** 2 + (2 * k) ** 2 + (x1 * x2 + k * k) ** 2
