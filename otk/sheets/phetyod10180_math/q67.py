"""ข้อ 67 — Differentiating both sides at (−1, 2) gives y′ = (y′ − 4)/4, so y′ = −4/3.

``check`` follows the curve on both sides of the point; the variant takes another point of the curve."""
from math import sqrt

PARAMS = {'x': -1}
ANSWER = -4 / 3
VARIANTS = [{'x': -1.1}]
TOL = 1e-4


def on_curve(x):
    def gap(y):
        return x * x / (1 + x * y) - sqrt(y + 2 * x * x) + 3
    y = 2.0
    for _ in range(100):
        y -= gap(y) * 2e-6 / (gap(y + 1e-6) - gap(y - 1e-6))
    assert abs(gap(y)) < 1e-9
    return y


def solve(x=-1):
    y = on_curve(x)
    q, r = (1 + x * y) ** 2, 2 * sqrt(y + 2 * x * x)
    # (2x(1 + xy) − x²y)/q − x³y′/q = (y′ + 4x)/r
    return ((2 * x * (1 + x * y) - x * x * y) / q - 4 * x / r) / (1 / r + x ** 3 / q)


def check(x=-1):
    h = 1e-4
    return (on_curve(x + h) - on_curve(x - h)) / (2 * h)
