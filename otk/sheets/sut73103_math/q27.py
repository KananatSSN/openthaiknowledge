"""ข้อ 27 — v(x) ในข้อ 26: v′ = y₁g/W = −k x ln x/2, v = (k x²/8)(1 − 2 ln x).

The answer is the coefficients of (x², x² ln x): (k/8, −k/4) = (1/8, −1/4). ``check`` integrates v′
from 1 and fits {x², x² ln x, 1} (v(1) = k/8 is absorbed by the constant).
"""

import math

from otk.sheets._shared.calculus import gauss, project, sample

from .q26 import wronskian

PARAMS = {"k": 1.0}
ANSWER = (0.125, -0.25)
VARIANTS = [{"k": 2.0}, {"k": -4.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return (k / 8, -k / 4)


def check(k=1.0):
    xs = sample(1.0, 3.0)
    vs = [gauss(lambda t: t * (k * math.log(t) / t) / wronskian(t), 1.0, x) for x in xs]
    fit = project(xs, vs, [lambda x: x * x, lambda x: x * x * math.log(x), lambda x: 1.0])
    # v(x) − v(1) = v(x) − k/8: the x² coefficient is unaffected by the constant shift
    return (fit[0], fit[1])
