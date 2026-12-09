"""ข้อ 23 — z = u² ln w + w cos u, u = tan(xy), w = ln x/y: ∂z/∂x = (2u ln w − w sin u)·y sec²(xy) + (u²/w + cos u)·1/(x y).

The answer is ∂z/∂x at (x, y) = (2, 0.3) and (3, 0.2). ``check`` differences z(x, y) in x (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 1.0}
POINTS = ((2.0, 0.3), (3.0, 0.2))
VARIANTS = [{"c": 2.0}, {"c": 0.5}, {"c": -1.0}]
TOL = 1e-6


def _z(c, x, y):
    u, w = math.tan(x * y), math.log(x) / y
    return u * u * math.log(w) + c * w * math.cos(u)


def solve(c=1.0):
    out = []
    for x, y in POINTS:
        u, w = math.tan(x * y), math.log(x) / y
        z_u, z_w = 2 * u * math.log(w) - c * w * math.sin(u), u * u / w + c * math.cos(u)
        out.append(z_u * y / math.cos(x * y) ** 2 + z_w / (x * y))
    return tuple(out)


def check(c=1.0):
    return tuple(deriv(lambda s: _z(c, s, y), x) for x, y in POINTS)


ANSWER = solve()
