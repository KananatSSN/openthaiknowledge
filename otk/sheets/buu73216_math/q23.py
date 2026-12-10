"""ข้อ 23 — ∫₋₁⁻¹√(f + g)dx = 0: the limits are equal (whatever f and g are).

The answer is 0. ``check`` integrates concrete f, g with the given integrals by Gauss quadrature over [a, a] (``_data``).
"""

import math

from otk.sheets._shared.calculus import gauss

from ._data import witness

PARAMS = {"a": -1.0, "F": 5.0, "K": -3.0, "G": 4.0}
ANSWER = 0.0
VARIANTS = [{"a": 2.0}, {"F": 9.0}, {"a": 0.0, "G": 7.0}]
TOL = 1e-12


def solve(a=-1.0, F=5.0, K=-3.0, G=4.0):
    return 0.0


def check(a=-1.0, F=5.0, K=-3.0, G=4.0):
    f, g = witness(F, K, G)
    return gauss(lambda x: math.sqrt(abs(f(x) + g(x))), a, a)
