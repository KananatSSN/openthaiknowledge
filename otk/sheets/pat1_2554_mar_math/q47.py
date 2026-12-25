"""ข้อ 47 — the line passes through the means (153, 47): 47 + 0.9·2 = 48.8.

``weights`` and ``x`` are the four weights and 155. ``check`` finds the line of least squares."""
from fractions import Fraction

PARAMS = {'weights': (45, 45, 48, 50), 'x': 155}
ANSWER = Fraction(244, 5)
VARIANTS = [{'x': 150}, {'x': 160}, {'weights': (47, 47, 50, 52)}]


def solve(weights, x):
    return Fraction(sum(weights), 4) + Fraction(9, 10) * (x - 153)


def check(weights, x):
    xs = (150, 152, 154, 156)
    n, sx, sy = 4, sum(xs), sum(weights)
    sxx, sxy = sum(v * v for v in xs), sum(u * v for u, v in zip(xs, weights))
    b = Fraction(n * sxy - sx * sy, n * sxx - sx * sx)
    assert b == Fraction(9, 10)
    return (sy - b * sx) / n + b * x
