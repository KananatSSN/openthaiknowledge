"""ข้อ 45 — ความเร่งของ r = i − cos(kt) j − sin(kt) k (k = 2): r″ = k² cos(kt) j + k² sin(kt) k = 4 cos 2t j + 4 sin 2t k.

The answer is the coefficients (A, B) of cos(kt) j and sin(kt) k: (4, 4). ``check`` takes second differences and fits.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"k": 2.0}
ANSWER = (4.0, 4.0)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-5


def solve(k=2.0):
    return (k * k, k * k)


def check(k=2.0):
    h = 1e-4
    ts = [0.3, 0.9, 1.7, 2.6]

    def acc(t, f):
        return (f(t + h) - 2 * f(t) + f(t - h)) / (h * h)

    ay = [acc(t, lambda s: -math.cos(k * s)) for t in ts]
    az = [acc(t, lambda s: -math.sin(k * s)) for t in ts]
    return (project(ts, ay, [lambda t: math.cos(k * t)])[0], project(ts, az, [lambda t: math.sin(k * t)])[0])
