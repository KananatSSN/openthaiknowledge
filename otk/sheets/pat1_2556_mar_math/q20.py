"""ข้อ 20 — y = 3x − 2x⁻³, y′ = 3 + 6x⁻⁴ = 9 at x = 1: L is y = 9x − 8. x² − x + 1 = 9x − 8 gives x = 1, 9, and the distance is
8√(1 + 81) = 8√82.

The curve is (px⁴ − q)/x³, with p − q the height at x = 1, and the parabola passes through (1, 1): x(x − 1) = y − (p − q).
``check`` finds the slope numerically and the second point by search."""
import math

PARAMS = {'p': 3, 'q': 2}
ANSWER = 8 * math.sqrt(82)
TOL = 1e-4
VARIANTS = [{'p': 2, 'q': 1}, {'p': 4, 'q': 3}, {'p': 5, 'q': 1}]


def solve(p, q):
    m = p + 3 * q
    return abs(m - 1) * math.sqrt(1 + m * m)             # x² − (1 + m)x + m = 0 has roots 1 and m


def check(p, q):
    f = lambda x: (p * x ** 4 - q) / x ** 3
    h = 1e-5
    m = (f(1 + h) - f(1 - h)) / (2 * h)
    line = lambda x: f(1) + m * (x - 1)
    g = lambda x: x * (x - 1) - line(x) + f(1)
    lo, hi = 1.5, 1000.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return math.dist((1, line(1)), (lo, line(lo)))
