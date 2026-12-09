"""ข้อ 12 (digest 15) — ∫₁⁸f = 6, ∫₁⁸g = −3, ∫₄⁸f = 2: ∫₁⁴ f = ∫₁⁸ f − ∫₄⁸ f = 6 − 2 = 4.

The answer is the value. ``check`` integrates witness functions with the given integrals (``_data``).
"""

from ._data import integral, witnesses

PARAMS = {"F": 6.0, "G": -3.0, "H": 2.0}
ANSWER = 4.0
VARIANTS = [{"F": 1.0}, {"G": 5.0}, {"F": -2.0, "G": 0.5, "H": 3.0}]
TOL = 1e-9


def solve(F=6.0, G=-3.0, H=2.0):
    return F - H


def check(F=6.0, G=-3.0, H=2.0):
    f, g = witnesses(F, G, H)
    return integral(f, 1.0, 4.0)
