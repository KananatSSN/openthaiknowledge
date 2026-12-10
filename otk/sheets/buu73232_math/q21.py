"""ข้อ 21 — y³ dy/dx = y² e^{kx} (k = 2): for y ≠ 0, y y′ = e^{kx}, so y²/2 = e^{kx}/k + C: y² = (2/k)e^{kx} + C = e^{2x} + C
(y = 0 is also a solution, lost in dividing by y²).

The answer is the coefficient 2/k on e^{kx} in y². ``check`` integrates with RK4 from (0, 2) and fits y² on (e^{kx}, 1).
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 2.0}
ANSWER = 1.0
VARIANTS = [{"k": 1.0}, {"k": 4.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=2.0):
    return 2 / k


def check(k=2.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [math.exp(k * x) / s[0]], 0.0, [2.0], xs)
    return project(xs, [y * y for y in ys], [lambda x: math.exp(k * x), lambda x: 1.0])[0]
