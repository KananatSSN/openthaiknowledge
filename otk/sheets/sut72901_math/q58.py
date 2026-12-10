"""ข้อ 58 — ผลรวมของ f_xx = 12x ที่จุดวิกฤตทั้งสอง: 12(−1 + 4) = 36. ``check``: finite-difference Hessian at ข้อ 57's numeric points."""

from otk.sheets.sut73092_math._crit import hessian

from . import q57
from ._f57 import f

PARAMS = {"a": 1.0}
ANSWER = 36.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-4


def solve(a=1.0):
    return sum(12 * x for x, _ in q57.solve(a))


def check(a=1.0):
    return sum(hessian(lambda x, y: f(a, x, y), x, y, h=1e-2)[0] for x, y in q57.check(a))
