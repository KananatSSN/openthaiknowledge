"""ข้อ 24 — ∫₋₁²(3f + g/2)dx = 3F + G/2 = 15 + 2 = 17.

The answer is 17. ``check`` integrates concrete f, g with the given integrals by Gauss quadrature (``_data``).
"""

from otk.sheets._shared.calculus import gauss

from ._data import witness

PARAMS = {"F": 5.0, "K": -3.0, "G": 4.0}
ANSWER = 17.0
VARIANTS = [{"F": 1.0}, {"G": -6.0}, {"F": 2.0, "K": 1.0}]
TOL = 1e-10


def solve(F=5.0, K=-3.0, G=4.0):
    return 3 * F + G / 2


def check(F=5.0, K=-3.0, G=4.0):
    f, g = witness(F, K, G)
    return gauss(lambda x: 3 * f(x) + g(x) / 2, -1.0, 0.0) + gauss(lambda x: 3 * f(x) + g(x) / 2, 0.0, 2.0)
