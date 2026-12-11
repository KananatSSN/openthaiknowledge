"""ข้อ 24 — continuity at 1: (c + 1)·g(1) = 2 + 10, and g(1) = 4, so c = 2. g has a minimum at 2, so g′(2) = 0 and
f′(2) = 2c·2·g(2) + (4c + 1)·0 = 4c·(−1) = −8.

g has its minimum (gx, gy) and g(1) = g1; the left piece is mx + b. ``check`` takes a concrete
g = gy + K(x − gx)² and differentiates f numerically."""
from fractions import Fraction

PARAMS = {'gx': 2, 'gy': -1, 'g1': 4, 'm': 2, 'b': 10}
ANSWER = -8
TOL = 1e-6
VARIANTS = [{'gy': 0}, {'gx': 3, 'gy': 1, 'g1': 6}, {'m': 1, 'b': 5}]


def solve(gx=2, gy=-1, g1=4, m=2, b=10):
    c = Fraction(m + b, g1) - 1
    return 2 * c * gx * gy


def check(gx=2, gy=-1, g1=4, m=2, b=10):
    K = (g1 - gy) / (1 - gx) ** 2
    assert K > 0
    g = lambda x: gy + K * (x - gx) ** 2
    c = (m + b) / g(1) - 1
    f = lambda x: (c * x * x + 1) * g(x) if x >= 1 else m * x + b
    assert abs(f(1) - f(1 - 1e-12)) < 1e-9
    h = 1e-6
    return (f(gx + h) - f(gx - h)) / (2 * h)
