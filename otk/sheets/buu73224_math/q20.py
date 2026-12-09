"""ข้อ 20 — f = z² sinh(xy) − xy e^z − 2xy³z² + x⁸y ln z: f_z = 2z sinh(xy) − xy e^z − 4xy³z + x⁸y/z.

The answer is f_z at (x, y, z) = (0.5, 1, 2) and (1, −0.5, 1.5). ``check`` differences in z (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
POINTS = ((0.5, 1.0, 2.0), (1.0, -0.5, 1.5))
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.0}]
TOL = 1e-6


def _f(k, x, y, z):
    return z * z * math.sinh(x * y) - x * y * math.exp(z) - k * x * y ** 3 * z * z + x ** 8 * y * math.log(z)


def solve(k=2.0):
    return tuple(2 * z * math.sinh(x * y) - x * y * math.exp(z) - 2 * k * x * y ** 3 * z + x ** 8 * y / z for x, y, z in POINTS)


def check(k=2.0):
    return tuple(deriv(lambda t: _f(k, x, y, t), z) for x, y, z in POINTS)


ANSWER = solve()
