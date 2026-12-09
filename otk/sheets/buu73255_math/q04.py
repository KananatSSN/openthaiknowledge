"""ข้อ 4 — y″ − (2/x²)y = k/x³ (k = 3) with y_c = c₁x² + c₂/x: variation of parameters (W = −3) gives
y_p = −(k/3)(ln x)/x, so y = c₁x² + c₂/x − (ln x)/x for x > 0. The answer is the coefficient −k/3 = −1.

``check`` integrates from x = 1 with RK4 and fits {(ln x)/x, x², 1/x}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 3.0}
ANSWER = -1.0
VARIANTS = [{"k": 6.0}, {"k": -1.5}, {"k": 1.0}]
TOL = 1e-6


def solve(k=3.0):
    # u₁′ = −y₂r/W, u₂′ = y₁r/W with y₁ = x², y₂ = 1/x, W = −3, r = k/x³
    return -k / 3


def check(k=3.0):
    xs = sample(1.0, 3.0, 12)
    ys = trajectory(lambda x, s: [s[1], 2 * s[0] / (x * x) + k / x ** 3], 1.0, [0.2, 0.1], xs)
    return project(xs, ys, [lambda x: math.log(x) / x, lambda x: x * x, lambda x: 1 / x])[0]
