"""ข้อ 20 (digest 23) — orthogonal trajectories of y = ax²/2 + x + c (a = 1): the family's slope is ax + 1, so the trajectories satisfy
y′ = −1/(ax + 1): y = −(1/a)ln|ax + 1| + C = −ln|x + 1| + C.

The answer is the coefficient of ln|ax + 1|. ``check`` takes the family's slope by differencing its member through each point,
integrates the orthogonal direction by RK4 from (0, 0), and fits y on (ln(ax + 1), 1).
"""

import math

from otk.sheets._shared.calculus import project, trajectory
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 1.0}
ANSWER = -1.0
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-6


def solve(a=1.0):
    return -1 / a


def check(a=1.0):
    def slope(x, y):
        c = y - a * x * x / 2 - x
        return deriv(lambda s: a * s * s / 2 + s + c, x)

    xs = [0.1 * i for i in range(8)]
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 0.0, [0.0], xs, 200)
    return project(xs, ys, [lambda x: math.log(a * x + 1), lambda x: 1.0])[0]
