"""ข้อ 18 — กำหนด ∫₁⁹f = 6, ∫₄⁹f = 11, ∫₉¹g = 3: ∫₁⁹g = −∫₉¹g = −H = −3.

The answer is -3.0. ``check`` integrates concrete functions with the given integrals (``_data``).
"""

from ._data import integral, witness

PARAMS = {"F": 6.0, "G": 11.0, "H": 3.0}
ANSWER = -3.0
VARIANTS = [{"F": 2.0}, {"G": -4.0}, {"H": 8.0, "F": 10.0}]
TOL = 1e-10


def solve(F=6.0, G=11.0, H=3.0):
    return -H


def check(F=6.0, G=11.0, H=3.0):
    f, g = witness(F, G, H)
    return integral(g, 1.0, 9.0)
