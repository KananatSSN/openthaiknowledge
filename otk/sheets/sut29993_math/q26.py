"""ข้อ 26 — g(x) = ∛(f(a + bx)) + sin(f(a + bx)): g′(0) = b f′(a)((1/3)f(a)^{−2/3} + cos f(a)).

The printed answer is that formula; to check it, f is taken as c₀ + c₁u + c₂u² (c = 1, 2, 1) with a = 1,
b = 2, and the answer is the number it gives. ``check`` differentiates g numerically.
"""

import math

PARAMS = {"a": 1.0, "b": 2.0, "c0": 1.0, "c1": 2.0, "c2": 1.0}
ANSWER = 2 * 4 * ((1 / 3) * 4 ** (-2 / 3) + math.cos(4.0))
VARIANTS = [{"a": 0.0}, {"b": -1.0}, {"c0": 3.0, "c2": -0.5}]
TOL = 1e-6


def _cbrt(v):
    return math.copysign(abs(v) ** (1 / 3), v)


def solve(a=1.0, b=2.0, c0=1.0, c1=2.0, c2=1.0):
    fa = c0 + c1 * a + c2 * a * a
    dfa = c1 + 2 * c2 * a
    return b * dfa * ((1 / 3) * abs(fa) ** (-2 / 3) + math.cos(fa))


def check(a=1.0, b=2.0, c0=1.0, c1=2.0, c2=1.0):
    def g(x):
        u = a + b * x
        f = c0 + c1 * u + c2 * u * u
        return _cbrt(f) + math.sin(f)

    h = 1e-6
    return (g(h) - g(-h)) / (2 * h)
