"""ข้อ 14 — L⁻¹{k/(s(s² + w²))} by convolution (k = 6, w = 3): 1 * (k/w) sin wt = ∫₀ᵗ (k/w) sin wτ dτ = (k/w²)(1 − cos wt)
= (2/3)(1 − cos 3t).

The answer is f at t = 0.5, 1, 2. ``check`` evaluates the convolution integral by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 6.0, "w": 3.0}
T = (0.5, 1.0, 2.0)
ANSWER = tuple(2 / 3 * (1 - math.cos(3 * t)) for t in T)
VARIANTS = [{"k": 1.0}, {"w": 1.0}, {"k": -2.0, "w": 0.5}]
TOL = 1e-9


def solve(k=6.0, w=3.0):
    return tuple(k / w ** 2 * (1 - math.cos(w * t)) for t in T)


def check(k=6.0, w=3.0):
    return tuple(gauss(lambda u: k / w * math.sin(w * u), 0.0, t) for t in T)
