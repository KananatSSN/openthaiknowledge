"""ข้อ 1.5 — ∫ₐᵇf = F (F = 1), ∫ₐᵇg = G (G = 2): ∫_b^a(2f − 3g) = −(2F − 3G) = 4.

The answer is the value. ``check`` integrates witness functions (f ≡ F, g ≡ G on [0, 1]) by Gauss quadrature in the reversed
orientation.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"F": 1.0, "G": 2.0}
ANSWER = 4.0
VARIANTS = [{"F": 0.0}, {"G": -1.0}, {"F": 3.0, "G": 0.5}]
TOL = 1e-12


def solve(F=1.0, G=2.0):
    return -(2 * F - 3 * G)


def check(F=1.0, G=2.0):
    return gauss(lambda x: 2 * F - 3 * G, 1.0, 0.0)
