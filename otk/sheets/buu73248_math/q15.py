"""ข้อ 15 — y″ + w²y = sec(wx) (w = 2) by variation of parameters: y_p = (1/w²)cos(wx) ln|cos wx| + (x/w) sin wx.

The answer is the coefficients of (cos wx ln|cos wx|, x sin wx): (1/4, 1/2). ``check`` integrates from zero data with RK4
and fits {cos wx ln cos wx, x sin wx, cos wx, sin wx}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"w": 2.0}
ANSWER = (0.25, 0.5)
VARIANTS = [{"w": 1.0}, {"w": 3.0}, {"w": 0.5}]
TOL = 1e-6


def solve(w=2.0):
    return (1 / w ** 2, 1 / w)


def check(w=2.0):
    xs = sample(0.0, 0.6 / w, 12)
    ys = trajectory(lambda x, s: [s[1], 1 / math.cos(w * x) - w * w * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: math.cos(w * x) * math.log(math.cos(w * x)), lambda x: x * math.sin(w * x),
             lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return project(xs, ys, basis)[:2]
