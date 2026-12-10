"""ข้อ 11 — L{f}, f = c₁ on [0, c₁), t on [c₁, c₂), c₂ for t ≥ c₂ (c₁ = 2, c₂ = 3): f = c₁ + (t − c₁)u(t − c₁)
− (t − c₂)u(t − c₂), so F(s) = c₁/s + (e^{−c₁s} − e^{−c₂s})/s² = 2/s + (e^{−2s} − e^{−3s})/s².

The answer is F at s = 1, 2, 3. ``check`` integrates numerically, cut at c₁ and c₂.
"""

import math

from ._lap import transform

PARAMS = {"c1": 2.0, "c2": 3.0}
ANSWER = tuple(2 / s + (math.exp(-2 * s) - math.exp(-3 * s)) / s ** 2 for s in (1.0, 2.0, 3.0))
VARIANTS = [{"c1": 1.0}, {"c2": 5.0}, {"c1": 0.5, "c2": 1.5}]
TOL = 1e-8
S = (1.0, 2.0, 3.0)


def solve(c1=2.0, c2=3.0):
    return tuple(c1 / s + (math.exp(-c1 * s) - math.exp(-c2 * s)) / s ** 2 for s in S)


def check(c1=2.0, c2=3.0):
    def f(t):
        return c1 if t < c1 else (t if t < c2 else c2)

    return tuple(transform(f, s, (c1, c2)) for s in S)
