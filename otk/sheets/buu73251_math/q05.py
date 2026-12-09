"""ข้อ 5 — แนววิถีตั้งฉากกับ y² + 2ay − x² = c (a = 1): the family has y′ = x/(y + a), the trajectories
y′ = −(y + a)/x, so x(y + a) = C. The answer is a = 1, the shift in x(y + a).

``check`` integrates the perpendicular field with RK4 and finds a by least squares on x·y + a·x = C.
"""

import numpy as np

from otk.sheets._shared.calculus import sample, trajectory

PARAMS = {"a": 1.0}
ANSWER = 1.0
VARIANTS = [{"a": 2.0}, {"a": -1.5}, {"a": 0.0}]
TOL = 1e-6


def solve(a=1.0):
    return a


def check(a=1.0):
    def slope(x, y):
        h = 1e-6
        c = y * y + 2 * a * y - x * x

        sign = 1.0 if y + a > 0 else -1.0

        def g(xx):
            return -a + sign * np.sqrt(a * a + c + xx * xx)   # the branch through (x, y)

        return (g(x + h) - g(x - h)) / (2 * h)

    xs = sample(1.0, 2.0)
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 1.0, [1.0], xs)
    # x·y = C − a·x: fit (C, −a)
    m = np.column_stack([np.ones(len(xs)), xs])
    (big_c, minus_a), *_ = np.linalg.lstsq(m, np.array([x * y for x, y in zip(xs, ys)]), rcond=None)
    return -float(minus_a)
