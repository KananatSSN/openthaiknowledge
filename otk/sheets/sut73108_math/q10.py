"""ข้อ 10 — ผลเฉลยทั่วไปของ y′ = a sec(y/x) + y/x (a = 1).

With v = y/x: x v′ = a sec v, so cos v dv = a dx/x and sin(y/x) − a ln|x| = c. The answer
is the coefficients of (sin(y/x), ln|x|): (1, −1).

``check`` integrates one solution with RK4 and measures the ln x coefficient that keeps
sin(y/x) − k ln x constant along it.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"a": 1.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"a": 0.5}, {"a": 2.0}, {"a": -1.0}]
TOL = 1e-8


def solve(a=1.0):
    return (1.0, -a)


def check(a=1.0):
    x0, y0, x1 = 1.0, 0.2, 1.15
    y1 = rk4(lambda x, s: [a / math.cos(s[0] / x) + s[0] / x], x0, [y0], x1)[0]
    k = (math.sin(y1 / x1) - math.sin(y0 / x0)) / (math.log(x1) - math.log(x0))
    return (1.0, -k)
