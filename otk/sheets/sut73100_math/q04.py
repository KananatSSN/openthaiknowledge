"""ข้อ 4 — ∭ xyz บนพีระมิดยอด (0,0,0), (a,0,0), (a,a,0), (a,0,a), a = 2.

The pyramid is 0 ≤ x ≤ a, y ≥ 0, z ≥ 0, y + z ≤ x. Over the triangle y + z ≤ x,
∬ yz = x⁴/24, so the integral is ∫₀^a x⁵/24 dx = a⁶/144 = 4/9 for a = 2.

``check`` integrates in the order x, z, y with Gauss–Legendre (exact for polynomials).
"""

from fractions import Fraction

from otk.sheets._shared.calculus import gauss3

PARAMS = {"a": Fraction(2)}
ANSWER = Fraction(4, 9)
VARIANTS = [{"a": Fraction(1)}, {"a": Fraction(3)}, {"a": Fraction(3, 2)}]
TOL = 1e-9


def solve(a=Fraction(2)):
    return Fraction(a) ** 6 / 144


def check(a=Fraction(2)):
    a = float(a)
    return gauss3(lambda x, z, y: x * y * z, 0.0, a, lambda x: 0.0, lambda x: x,
                  lambda x, z: 0.0, lambda x, z: x - z, n=8)
