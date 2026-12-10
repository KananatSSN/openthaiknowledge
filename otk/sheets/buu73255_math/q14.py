"""ข้อ 14 — L⁻¹{1/((s − a)(s − b))} by convolution (a = 1, b = −3): e^{at} * e^{bt} = ∫₀ᵗ e^{aτ}e^{b(t−τ)} dτ
= (e^{at} − e^{bt})/(a − b) = (eᵗ − e^{−3t})/4.

The answer is f at t = 0.5, 1, 2. ``solve`` uses the closed form; ``check`` evaluates the convolution integral by Gauss
quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0, "b": -3.0}
T = (0.5, 1.0, 2.0)
ANSWER = tuple((math.exp(t) - math.exp(-3 * t)) / 4 for t in T)
VARIANTS = [{"a": 2.0}, {"b": 0.0}, {"a": -1.0, "b": -2.0}]
TOL = 1e-9


def solve(a=1.0, b=-3.0):
    return tuple((math.exp(a * t) - math.exp(b * t)) / (a - b) for t in T)


def check(a=1.0, b=-3.0):
    return tuple(gauss(lambda u, t=t: math.exp(a * u) * math.exp(b * (t - u)), 0.0, t) for t in T)
