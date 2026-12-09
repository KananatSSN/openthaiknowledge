"""ข้อ 8 — ∫₀¹⟨4t, bᵗ, t² cos t³⟩dt (b = 2) = ⟨2, (b − 1)/ln b, (sin 1)/3⟩ = ⟨2, 1/ln 2, (sin 1)/3⟩.

The answer is the vector. ``check`` integrates each component by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = (2.0, 1 / math.log(2), math.sin(1) / 3)
VARIANTS = [{"b": 3.0}, {"b": math.e}, {"b": 0.5}]
TOL = 1e-10


def solve(b=2.0):
    return (2.0, (b - 1) / math.log(b), math.sin(1) / 3)


def check(b=2.0):
    return tuple(gauss(f, 0.0, 1.0) for f in (lambda t: 4 * t, lambda t: b ** t, lambda t: t * t * math.cos(t ** 3)))
