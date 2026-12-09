"""ข้อ 19 — f(x, y) = (x² − y²)/(x + y) (x ≠ −y), 2x (x = −y), at (a, −a) (a = 1): off the line f = x − y → 2a = 2 = f(a, −a),
so ต่อเนื่อง.

The answer is (continuous, limit, value) = (True, 2, 2). ``check`` samples f on a small circle around the point.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = (True, 2.0, 2.0)
VARIANTS = [{"a": -2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-6


def _f(x, y):
    return (x * x - y * y) / (x + y) if x != -y else 2 * x


def solve(a=1.0):
    return (True, 2 * a, 2 * a)


def check(a=1.0):
    r = 1e-7
    near = [_f(a + r * math.cos(t), -a + r * math.sin(t)) for t in (0.1 + k * 0.7 for k in range(9))]
    lim = sum(near) / len(near)
    value = _f(a, -a)
    return (max(abs(v - value) for v in near) < 1e-5, lim, value)
