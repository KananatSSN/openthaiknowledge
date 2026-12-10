"""ข้อ 8 — W(f, g) = K e^{4x} with f = e^{2x} (K = 3): e^{2x}g′ − 2e^{2x}g = K e^{4x}, so (g e^{−2x})′ = K and
g = (Kx + C)e^{2x}. The answer is K, the coefficient of x e^{2x}: 3.

``check`` integrates g′ = 2g + K e^{2x} with RK4 and fits {x e^{2x}, e^{2x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"K": 3.0}
ANSWER = 3.0
VARIANTS = [{"K": 1.0}, {"K": -2.0}, {"K": 0.5}]
TOL = 1e-7


def solve(K=3.0):
    return K


def check(K=3.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [2 * s[0] + K * math.exp(2 * x)], 0.0, [0.7], xs)
    return project(xs, ys, [lambda x: x * math.exp(2 * x), lambda x: math.exp(2 * x)])[0]
