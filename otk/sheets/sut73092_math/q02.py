"""ข้อ 2 — D = f_xx f_yy − f_xy² ที่จุดวิกฤต (−1, (2k + 1)π) ของ x eˣ + y + sin y (k = 3).

f_xx = (2 + x)eˣ, f_yy = −sin y = 0 there, f_xy = 0, so D = 0. ``check`` uses a finite-difference Hessian.
"""

import math

from ._crit import hessian

PARAMS = {"k": 3}
ANSWER = 0.0
VARIANTS = [{"k": 0}, {"k": -1}, {"k": 5}]
TOL = 1e-5


def solve(k=3):
    x, y = -1.0, (2 * k + 1) * math.pi
    f_xx, f_yy, f_xy = (2 + x) * math.exp(x), -math.sin(y), 0.0
    return round(f_xx * f_yy - f_xy ** 2, 12)  # sin((2k + 1)π) = 0 up to rounding


def check(k=3):
    fxx, fyy, fxy = hessian(lambda x, y: x * math.exp(x) + y + math.sin(y), -1.0, (2 * k + 1) * math.pi)
    return fxx * fyy - fxy ** 2
