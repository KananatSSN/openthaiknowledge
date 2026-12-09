"""ข้อ 27 — dy/dx = k y csc²x (k = 1): dy/y = k csc²x dx, ln|y| = −k cot x + C, y = A e^{−k cot x}.

The answer is the exponent's coefficient on cot x, −k. ``check`` integrates with RK4 from (0.5, 1) and fits ln y on
(cot x, 1).
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = -1.0
VARIANTS = [{"k": 2.0}, {"k": -0.5}, {"k": 0.3}]
TOL = 1e-7


def solve(k=1.0):
    return -k


def check(k=1.0):
    xs = sample(0.5, 2.5)
    ys = trajectory(lambda x, s: [k * s[0] / math.sin(x) ** 2], 0.5, [1.0], xs)
    return project(xs, [math.log(y) for y in ys], [lambda x: 1 / math.tan(x), lambda x: 1.0])[0]
