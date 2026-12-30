"""ข้อ 55 — The tangent y = √2(x − 1) meets the X axis at (1, 0), so R = (0, −√2) and the area is 2π.

``check`` takes the slope numerically on the lower branch; p is minus the x-coordinate of P."""
from math import hypot, pi, sqrt

PARAMS = {'p': 1}
ANSWER = 2 * pi
VARIANTS = [{'p': 2}]
TOL = 1e-6


def solve(p=1):
    # tangent at (−p, y₀): x₀x = −1 on the axis, so Q = (1/p, 0)
    y0 = -2 * sqrt(p * p + 1)
    return pi * (((1 / p - p) / 2) ** 2 + (y0 / 2) ** 2)


def check(p=1):
    def y(x):
        return -2 * sqrt(x * x + 1)
    h = 1e-5
    slope = (y(-p + h) - y(-p - h)) / (2 * h)
    qx = -p - y(-p) / slope
    return pi * hypot((qx - p) / 2, y(-p) / 2) ** 2
