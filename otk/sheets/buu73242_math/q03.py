"""ข้อ 3 — y″ − 10y′ + 25y = 0: the double root 5 gives y = (c₁ + c₂x)e^{5x}; y(0) = y₀ = 0 and y′(0) = v₀ = 8 give c₁ = y₀,
c₂ = v₀ − 5y₀: y = 8xe^{5x}.

The answer is (c₁, c₂). ``check`` integrates the IVP by RK4 and projects the values on (e^{5x}, xe^{5x}).
"""

import math

from otk.sheets._shared.calculus import project, trajectory

PARAMS = {"y0": 0.0, "v0": 8.0}
ANSWER = (0.0, 8.0)
VARIANTS = [{"y0": 1.0}, {"v0": 0.0}, {"y0": -2.0, "v0": 3.0}]
TOL = 1e-7


def solve(y0=0.0, v0=8.0):
    return (y0, v0 - 5 * y0)


def check(y0=0.0, v0=8.0):
    xs = [i / 10 for i in range(8)]
    ys = trajectory(lambda x, s: [s[1], 10 * s[1] - 25 * s[0]], 0.0, [y0, v0], xs, 1000)
    return project(xs, ys, [lambda x: math.exp(5 * x), lambda x: x * math.exp(5 * x)])
