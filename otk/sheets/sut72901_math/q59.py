"""ข้อ 59 — ผลรวมของ D = f_xx f_yy − f_xy² = 24a x − 36 ที่จุดวิกฤตทั้งสอง (a = 1): 60 + (−60) = 0. ``check``: finite-difference Hessian."""

from otk.sheets.sut73092_math._crit import hessian

from . import q57
from ._f57 import f

PARAMS = {"a": 1.0}
ANSWER = 0.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-3


def solve(a=1.0):
    return sum(12 * x * 2 * a - 36 for x, _ in q57.solve(a))


def check(a=1.0):
    total = 0.0
    for x, y in q57.check(a):
        fxx, fyy, fxy = hessian(lambda x, y: f(a, x, y), x, y, h=1e-2)
        total += fxx * fyy - fxy ** 2
    return round(total, 6)  # step 1e-2: second differences are exact for a cubic up to rounding
