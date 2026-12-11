"""ข้อ 27 — with z = x + iy, A is y − 2 + x² ≤ 0, i.e. y ≤ 2 − x², and B is y ≥ 0: the cap of the parabola above the
x-axis, area (2/3)(2√2)(2) = 8√2/3.

A: y ≤ c − kx². ``check`` integrates max(0, c − kx²) by Simpson's rule."""
import math

PARAMS = {'c': 2, 'k': 1}
ANSWER = 8 * math.sqrt(2) / 3
TOL = 1e-6
VARIANTS = [{'c': 4}, {'c': 1, 'k': 2}, {'c': 3, 'k': 3}]


def solve(c=2, k=1):
    return 4 * c * math.sqrt(c / k) / 3


def check(c=2, k=1):
    R = 2 * math.sqrt(c / k) + 1
    n = 200000
    h = 2 * R / n
    f = lambda x: max(0.0, c - k * x * x)
    s = f(-R) + f(R) + sum((4 if i % 2 else 2) * f(-R + i * h) for i in range(1, n))
    return s * h / 3
