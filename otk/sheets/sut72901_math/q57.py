"""ข้อ 57 — จุดวิกฤตของ 2x³ + 6xy − 24x + y²: (−1, 3) and (4, −12). ``check``: Newton from a grid (sut73092 ``_crit``)."""

from otk.sheets.sut73092_math._crit import critical_points

from ._f57 import critical, f

PARAMS = {"a": 1.0}
ANSWER = ((-1.0, 3.0), (4.0, -12.0))
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-6


def solve(a=1.0):
    return critical(a)


def check(a=1.0):
    pts = critical_points(lambda x, y: f(a, x, y), span=15.0, count=13)
    return tuple(sorted((float(x), float(y)) for x, y in pts))
