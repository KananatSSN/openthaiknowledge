"""ข้อ 3 — y″ + y′ = p x + q, y(x₀) = y₀, y′(x₀) = v₀ (p = 2, q = 5, x₀ = 1, y₀ = 1/e + 6, v₀ = −1/e + 5).

Undetermined coefficients: y_p = A x² + B x with A = p/2, B = q − p. Then
y = A x² + B x + c₁ + c₂e^{−x}, with c₂ = (2A x₀ + B − v₀)e^{x₀} and
c₁ = y₀ − A x₀² − B x₀ − c₂e^{−x₀}. The answer is the coefficients of (x², x, 1, e^{−x}):
(1, 3, 2, 1), i.e. y = x² + 3x + 2 + e^{−x}.

``check`` integrates with RK4 and fits the samples to {x², x, 1, e^{−x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"p": 2.0, "q": 5.0, "x0": 1.0, "y0": 1 / math.e + 6, "v0": -1 / math.e + 5}
ANSWER = (1.0, 3.0, 2.0, 1.0)
VARIANTS = [{"y0": 0.0, "v0": 0.0}, {"p": 4.0, "q": 1.0}, {"x0": 0.0, "y0": 3.0, "v0": 2.0}]
TOL = 1e-7


def solve(p=2.0, q=5.0, x0=1.0, y0=1 / math.e + 6, v0=-1 / math.e + 5):
    a, b = p / 2, q - p
    c2 = (2 * a * x0 + b - v0) * math.exp(x0)
    return (a, b, y0 - a * x0 * x0 - b * x0 - c2 * math.exp(-x0), c2)


def check(p=2.0, q=5.0, x0=1.0, y0=1 / math.e + 6, v0=-1 / math.e + 5):
    xs = sample(x0, x0 + 2.0)
    ys = trajectory(lambda x, s: [s[1], p * x + q - s[1]], x0, [y0, v0], xs)
    return project(xs, ys, [lambda x: x * x, lambda x: x, lambda x: 1.0, lambda x: math.exp(-x)])
