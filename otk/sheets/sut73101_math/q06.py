"""ข้อ 6 — y″ + y′ = F, y(0) = y₀, y′(0) = v₀ ด้วยการแปลงลาปลาซ (F = 2, y₀ = 1, v₀ = −1).

s²Y − sy₀ − v₀ + sY − y₀ = F/s gives Y = F/s²(s+1) + (y₀(s+1) + v₀)/(s(s+1)), whose inverse is
y = F x + (y₀ + v₀ − F) + (F − v₀) e^{−x}. The answer is the coefficients of (x, 1, e^{−x}):
(2, −2, 3), i.e. y = 2x − 2 + 3e^{−x}.

``check`` integrates with RK4 and fits the samples to {x, 1, e^{−x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"F": 2.0, "y0": 1.0, "v0": -1.0}
ANSWER = (2.0, -2.0, 3.0)
VARIANTS = [{"F": 1.0}, {"y0": 0.0, "v0": 3.0}, {"F": -4.0, "y0": 2.0, "v0": 1.0}]
TOL = 1e-7


def solve(F=2.0, y0=1.0, v0=-1.0):
    return (F, y0 + v0 - F, F - v0)


def check(F=2.0, y0=1.0, v0=-1.0):
    xs = sample(0.0, 2.0)
    ys = trajectory(lambda x, s: [s[1], F - s[1]], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: x, lambda x: 1.0, lambda x: math.exp(-x)])
