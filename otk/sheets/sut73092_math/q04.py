"""ข้อ 4 — D(u, v) = f_xx f_yy − f_xy² = 36uv − 9a² for x³ + y³ − 3a xy; D(0.5, 0.5) = 0 (a = 1).

``check`` uses a finite-difference Hessian.
"""

from ._crit import hessian

PARAMS = {"a": 1.0, "u": 0.5, "v": 0.5}
ANSWER = 0.0
VARIANTS = [{"u": 1.0}, {"a": 2.0}, {"u": -0.5, "v": 1.5}]
TOL = 1e-5


def solve(a=1.0, u=0.5, v=0.5):
    return 36 * u * v - 9 * a * a


def check(a=1.0, u=0.5, v=0.5):
    fxx, fyy, fxy = hessian(lambda x, y: x ** 3 + y ** 3 - 3 * a * x * y, u, v)
    return fxx * fyy - fxy ** 2
