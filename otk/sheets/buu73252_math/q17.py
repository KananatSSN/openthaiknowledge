"""ข้อ 17 — y″ + 4y′ + 5y = 0, y(0) = y₀, y′(0) = v₀ (1, 2): roots −2 ± i, general y = e^{−2x}(c₁cos x + c₂sin x);
c₁ = y₀, c₂ = (v₀ + 2y₀)/1 = 4: y = e^{−2x}(cos x + 4 sin x).

The answer is ((α, β), (c₁, c₂)) = ((−2, 1), (1, 4)). ``check`` takes numpy's roots, integrates with RK4 and fits
{e^{αx}cos βx, e^{αx}sin βx}.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"b": 4.0, "c": 5.0, "y0": 1.0, "v0": 2.0}
ANSWER = ((-2.0, 1.0), (1.0, 4.0))
VARIANTS = [{"c": 13.0}, {"v0": 0.0}, {"b": 2.0, "c": 10.0, "y0": -1.0}]
TOL = 1e-6


def solve(b=4.0, c=5.0, y0=1.0, v0=2.0):
    alpha, beta = -b / 2, math.sqrt(c - b * b / 4)
    return ((alpha, beta), (y0, (v0 - alpha * y0) / beta))


def check(b=4.0, c=5.0, y0=1.0, v0=2.0):
    z = max(np.roots([1.0, b, c]), key=lambda v: v.imag)
    alpha, beta = float(z.real), float(z.imag)
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [s[1], -b * s[1] - c * s[0]], 0.0, [y0, v0], xs)
    basis = [lambda x: math.exp(alpha * x) * math.cos(beta * x), lambda x: math.exp(alpha * x) * math.sin(beta * x)]
    return ((alpha, beta), project(xs, ys, basis))
