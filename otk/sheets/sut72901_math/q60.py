"""ข้อ 60 — ชนิดของจุดวิกฤต: (−1, 3) has D < 0 (saddle), (4, −12) has D > 0 and f_xx > 0 (minimum): option 5.

The answer is the kinds in the order of x: ("saddle", "minimum"). ``check`` classifies with a finite-difference Hessian.
"""

from otk.sheets.sut73092_math._crit import hessian

from . import q57
from ._f57 import f

PARAMS = {"a": 1.0}
ANSWER = ("saddle", "minimum")
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]


def _kind(d, fxx):
    if d < 0:
        return "saddle"
    return "minimum" if fxx > 0 else "maximum"


def solve(a=1.0):
    return tuple(_kind(24 * a * x - 36, 12 * x) for x, _ in q57.solve(a))


def check(a=1.0):
    out = []
    for x, y in q57.check(a):
        fxx, fyy, fxy = hessian(lambda x, y: f(a, x, y), x, y, h=1e-2)
        out.append(_kind(fxx * fyy - fxy ** 2, fxx))
    return tuple(out)
