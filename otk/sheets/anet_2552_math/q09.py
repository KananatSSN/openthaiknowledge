"""ข้อ 9 — the vertex is (2, 3) and the directrix x = 0: (y − 3)² = 8(x − 2), that is y² − 6y − 8x + 25 = 0.

``d`` and ``e`` are the −4 and −6 of the circle. The answer is the coefficients of y and x and the constant. ``check`` finds points of the
parabola from the two distances."""
import math
from fractions import Fraction

PARAMS = {'d': -4, 'e': -6}
ANSWER = (-6, -8, 25)
TOL = 1e-6
VARIANTS = [{'d': -2}, {'e': 4}, {'d': -6, 'e': -2}]


def solve(d, e):
    h, k = Fraction(-d, 2), Fraction(-e, 2)
    return -2 * k, -4 * h, k * k + 4 * h * h


def check(d, e):
    h, k = -d / 2, -e / 2

    def x_at(y):                                          # as far from (2h, k) as from x = 0
        lo, hi = 0.0, 1000.0
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if math.hypot(x - 2 * h, y - k) > x else (lo, x)
        return lo
    p, q, r = x_at(0), x_at(1), x_at(-1)
    D = -2 / (q + r - 2 * p)
    return -1 - D * q + D * p, D, -D * p
