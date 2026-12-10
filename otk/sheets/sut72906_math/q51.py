"""ข้อ 51 — จุดวิกฤตของ f = x³ + 6xy + 15x + a y² (a = 1) และชนิด.

f_x = 3x² + 6y + 15, f_y = 6x + 2ay: y = −3x/a, x² − 6x/a + 5 = 0, so x = 1, 5 (a = 1). D = 12ax − 36: (1, −3) is a
saddle (f = 7), (5, −15) a relative minimum, f = −25. The answer is ((point, kind, value), …) in the order of x.
``check`` finds the points by Newton's method and classifies them with a finite-difference Hessian.
"""

import math

from otk.sheets.sut73092_math._crit import critical_points, hessian

PARAMS = {"a": 1.0}
ANSWER = (((1.0, -3.0), "saddle", 7.0), ((5.0, -15.0), "minimum", -25.0))
VARIANTS = [{"a": 0.9}, {"a": 1.1}, {"a": 1.3}]  # two real points need a ≤ 3/√5
TOL = 1e-6


def _f(a, x, y):
    return x ** 3 + 6 * x * y + 15 * x + a * y * y


def _kind(d, fxx):
    if d < 0:
        return "saddle"
    return "minimum" if fxx > 0 else "maximum"


def solve(a=1.0):
    d = math.sqrt(9 / (a * a) - 5)
    out = []
    for x in sorted((3 / a - d, 3 / a + d)):
        y = -3 * x / a
        out.append(((x, y), _kind(12 * a * x - 36, 6 * x), _f(a, x, y)))
    return tuple(out)


def check(a=1.0):
    out = []
    for x, y in sorted(critical_points(lambda x, y: _f(a, x, y), span=20.0, count=15), key=lambda p: p[0]):
        fxx, fyy, fxy = hessian(lambda x, y: _f(a, x, y), x, y, h=1e-2)
        out.append(((float(x), float(y)), _kind(fxx * fyy - fxy ** 2, fxx), _f(a, x, y)))
    return tuple(out)
