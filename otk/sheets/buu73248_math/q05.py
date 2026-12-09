"""ข้อ 5 — y′ + y = e^{mx}y³ (m = 1), Bernoulli: v = y⁻² gives v′ − 2v = −2e^{mx}, so v = (2/(2 − m))e^{mx} + Ce^{2x} = 2eˣ + Ce^{2x}.

The answer is the coefficient of e^{mx} in y⁻²: 2. ``check`` integrates with RK4 and fits y⁻² on {e^{mx}, e^{2x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"m": 1.0}
ANSWER = 2.0
VARIANTS = [{"m": 0.0}, {"m": -1.0}, {"m": 3.0}]
TOL = 1e-7


def solve(m=1.0):
    return 2 / (2 - m)


def check(m=1.0):
    xs = sample(0.0, 0.5)
    ys = trajectory(lambda x, s: [math.exp(m * x) * s[0] ** 3 - s[0]], 0.0, [0.4], xs)
    return project(xs, [y ** -2 for y in ys], [lambda x: math.exp(m * x), lambda x: math.exp(2 * x)])[0]
