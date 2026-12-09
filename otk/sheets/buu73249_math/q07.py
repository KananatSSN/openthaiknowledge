"""ข้อ 7 — แนววิถีตั้งฉากกับ yᵐ = C sin x (m = 2): the family has y′ = (y/m) cot x, the trajectories y′ = −m tan x/y,
so y² = 2m ln|cos x| + C = 4 ln|cos x| + C. The answer is the coefficient 2m: 4.

``check`` takes the family's slope by a central difference of y(x) = (C sin x)^{1/m} through each point, integrates
the perpendicular field −1/slope with RK4, and fits y² on {ln cos x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"m": 2.0}
ANSWER = 4.0
VARIANTS = [{"m": 1.0}, {"m": 3.0}, {"m": 4.0}]
TOL = 1e-6


def solve(m=2.0):
    return 2 * m


def check(m=2.0):
    def slope(x, y):
        c = y ** m / math.sin(x)
        h = 1e-6
        return ((c * math.sin(x + h)) ** (1 / m) - (c * math.sin(x - h)) ** (1 / m)) / (2 * h)

    xs = sample(0.3, 1.0)
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 0.3, [3.0], xs)
    return project(xs, [y * y for y in ys], [lambda x: math.log(math.cos(x)), lambda x: 1.0])[0]
