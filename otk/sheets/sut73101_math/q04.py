"""ข้อ 4 — y″ − k²y = F e^{kx}, y(0) = y₀, y′(0) = v₀ (k = 2, F = 64, y₀ = 0, v₀ = 20).

Resonant forcing: y_p = A x e^{kx} with 2kA = F. Then y = c₁e^{kx} + c₂e^{−kx} + A x e^{kx}
with c₁ + c₂ = y₀ and k(c₁ − c₂) + A = v₀. The answer is (c₁, c₂, A) = (1, −1, 16):
y = e^{2x} − e^{−2x} + 16x e^{2x}.

``check`` integrates with RK4 and fits the samples to {e^{kx}, e^{−kx}, x e^{kx}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 2.0, "F": 64.0, "y0": 0.0, "v0": 20.0}
ANSWER = (1.0, -1.0, 16.0)
VARIANTS = [{"k": 1.0, "F": 4.0}, {"y0": 2.0, "v0": 0.0}, {"k": 3.0, "F": 12.0, "y0": 1.0, "v0": 1.0}]
TOL = 1e-7


def solve(k=2.0, F=64.0, y0=0.0, v0=20.0):
    a = F / (2 * k)
    half = (v0 - a) / k
    return ((y0 + half) / 2, (y0 - half) / 2, a)


def check(k=2.0, F=64.0, y0=0.0, v0=20.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [s[1], k * k * s[0] + F * math.exp(k * x)], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.exp(k * x), lambda x: math.exp(-k * x), lambda x: x * math.exp(k * x)])
