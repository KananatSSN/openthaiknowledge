"""ข้อ 2 — f = (x² + xy + y²)/x² เป็นฟังก์ชันเอกพันธ์ดีกรี 0 (f(tx, ty) = f(x, y)); dy/dx = 1 + v + v² with v = y/x gives
x v′ = 1 + v², arctan v = ln|x| + C, y = x tan(ln|x| + C).

The answer is (homogeneous?, degree, C for y(1) = y₁) with y₁ = 0: (True, 0, 0). ``solve`` reads the degree off the terms;
``check`` tests f(tx, ty) = tᵈ f(x, y) numerically and integrates with RK4 to read C = arctan(y/x) − ln x.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"y1": 0.0}
ANSWER = (True, 0, 0.0)
VARIANTS = [{"y1": 1.0}, {"y1": -0.5}, {"y1": 0.3}]
TOL = 1e-7


def _f(x, y):
    return (x * x + x * y + y * y) / (x * x)


def solve(y1=0.0):
    # numerator and denominator are both of total degree 2: degree 2 − 2 = 0
    return (True, 0, math.atan(y1))


def check(y1=0.0):
    ratios = [_f(2.0 * x, 2.0 * y) / _f(x, y) for x, y in ((1.0, 0.3), (-0.7, 1.2), (2.0, -1.0))]
    degree = round(math.log(ratios[0]) / math.log(2.0), 9) + 0.0
    homogeneous = max(ratios) - min(ratios) < 1e-12
    x2 = 1.4
    y2 = rk4(lambda x, s: [_f(x, s[0])], 1.0, [y1], x2)[0]
    return (homogeneous, int(degree), math.atan(y2 / x2) - math.log(x2))
