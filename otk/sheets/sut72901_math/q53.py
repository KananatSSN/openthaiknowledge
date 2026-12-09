"""ข้อ 53 — dy/dx ที่ (0, 0) สำหรับ y eˣ + 2xy = x eʸ + 2y: with F = y eˣ + 2xy − x eʸ − 2y, F_x = y eˣ + 2y − eʸ = −1 and
F_y = eˣ + 2x − x eʸ − 2 = −1, so dy/dx = −F_x/F_y = −1. ``check`` takes F_x, F_y by central differences.
"""

import math

PARAMS = {"c": 2.0}
ANSWER = -1.0
VARIANTS = [{"c": 3.0}, {"c": 0.5}, {"c": -1.0}]
TOL = 1e-7


def _F(x, y, c):
    """c is the coefficient of xy and y (2 on the sheet); (0, 0) stays on the curve."""
    return y * math.exp(x) + c * x * y - x * math.exp(y) - c * y


def solve(c=2.0):
    fx = 0 * 1 + c * 0 - 1.0
    fy = 1.0 + c * 0 - 0 - c
    return -fx / fy


def check(c=2.0):
    h = 1e-6
    fx = (_F(h, 0.0, c) - _F(-h, 0.0, c)) / (2 * h)
    fy = (_F(0.0, h, c) - _F(0.0, -h, c)) / (2 * h)
    return -fx / fy
