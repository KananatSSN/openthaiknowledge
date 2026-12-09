"""ข้อ 19 — กำหนด ∫₁⁹f = 6, ∫₄⁹f = 11, ∫₉¹g = 3: ∫₁⁹(3f − 2g) = 3F − 2(−H) = 18 + 6 = 24.

The answer is 24.0. ``check`` integrates concrete functions with the given integrals (``_data``).
"""

from ._data import integral, witness

PARAMS = {"F": 6.0, "G": 11.0, "H": 3.0}
ANSWER = 24.0
VARIANTS = [{"F": 2.0}, {"G": -4.0}, {"H": 8.0, "F": 10.0}]
TOL = 1e-10


def solve(F=6.0, G=11.0, H=3.0):
    return 3 * F + 2 * H


def check(F=6.0, G=11.0, H=3.0):
    f, g = witness(F, G, H)
    return integral(lambda x: 3 * f(x) - 2 * g(x), 1.0, 9.0)
