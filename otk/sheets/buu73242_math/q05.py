"""ข้อ 5 — y″ + 4y′ − 5y = beˣ (b = 3) with y_c = c₁e^{−5x} + c₂eˣ: eˣ is in y_c, so y_p = Axeˣ; substituting, 6A = b, A = 1/2:
y = c₁e^{−5x} + c₂eˣ + (1/2)xeˣ.

The answer is A. ``check`` integrates the IVP y(0) = y′(0) = 0 by RK4 and projects on (e^{−5x}, eˣ, xeˣ).
"""

import math

from otk.sheets._shared.calculus import project, trajectory

PARAMS = {"b": 3.0}
ANSWER = 0.5
VARIANTS = [{"b": 6.0}, {"b": -1.0}, {"b": 12.0}]
TOL = 1e-7


def solve(b=3.0):
    return b / 6


def check(b=3.0):
    xs = [i / 8 for i in range(9)]
    ys = trajectory(lambda x, s: [s[1], b * math.exp(x) - 4 * s[1] + 5 * s[0]], 0.0, [0.0, 0.0], xs, 1000)
    return project(xs, ys, [lambda x: math.exp(-5 * x), math.exp, lambda x: x * math.exp(x)])[2]
