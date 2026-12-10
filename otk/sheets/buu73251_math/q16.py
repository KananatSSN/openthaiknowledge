"""ข้อ 16 — y″ − 2ry′ + r²y = x⁻²e^{rx} (r = 1): with y = e^{rx}u the equation is u″ = x⁻², u = −ln x, so
y = (c₁ + c₂x)eˣ − eˣ ln x. The answer is the coefficient of e^{rx} ln x: −1.

``check`` integrates from x = 1 with RK4 and fits {e^{rx} ln x, e^{rx}, x e^{rx}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"r": 1.0, "k": 1.0}
ANSWER = -1.0
VARIANTS = [{"r": 2.0}, {"k": 3.0}, {"r": -1.0, "k": -2.0}]
TOL = 1e-6


def solve(r=1.0, k=1.0):
    """k scales the forcing k x⁻²e^{rx}: u = −k ln x."""
    return -k


def check(r=1.0, k=1.0):
    xs = sample(1.0, 2.0)
    ys = trajectory(lambda x, s: [s[1], k * math.exp(r * x) / (x * x) + 2 * r * s[1] - r * r * s[0]], 1.0, [0.3, -0.2], xs)
    basis = [lambda x: math.exp(r * x) * math.log(x), lambda x: math.exp(r * x), lambda x: x * math.exp(r * x)]
    return project(xs, ys, basis)[0]
