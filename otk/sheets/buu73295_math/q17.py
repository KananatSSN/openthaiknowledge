"""ข้อ 17 — f = 3 (x ≤ 1), 3x² + 1 (1 < x ≤ 3), 1/(cos²x + 1) (x > 3); ∫₀ᵇf (b = 2) = ∫₀¹3 + ∫₁²(3x² + 1) = 3 + 8 = 11.

The answer is the integral. ``solve`` uses the antiderivatives on each piece; ``check`` integrates f by Gauss quadrature, split
at the pieces' ends.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = 11.0
VARIANTS = [{"b": 0.5}, {"b": 3.0}, {"b": 1.5}]
TOL = 1e-9


def f(x):
    if x <= 1:
        return 3.0
    if x <= 3:
        return 3 * x * x + 1
    return 1 / (math.cos(x) ** 2 + 1)


def solve(b=2.0):
    if b <= 1:
        return 3 * b
    return 3 + (min(b, 3) ** 3 + min(b, 3)) - 2


def check(b=2.0):
    cuts = [0.0] + [c for c in (1.0, 3.0) if c < b] + [b]
    return sum(gauss(f, lo, hi) for lo, hi in zip(cuts, cuts[1:]))
