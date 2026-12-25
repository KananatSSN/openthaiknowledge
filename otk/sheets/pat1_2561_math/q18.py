"""ข้อ 18 — z₁ = −1 + i and z̄₂ = −1 − i are perpendicular and both of length √2, so |az₁ + bz̄₂|² = 2(a² + b²) = 4.

``size`` is the given modulus 2. ``check`` takes (a, b) in many directions, scales each to fit, and measures a² + b²."""
import math
from fractions import Fraction

PARAMS = {'size': 2}
ANSWER = 2
VARIANTS = [{'size': 1}, {'size': 3}, {'size': 6}]


def solve(size):
    return Fraction(size * size, 2)


def check(size):
    z1 = (1 + 7j) / (2 - 1j) ** 2
    w = ((1 + 3j) / (1 - 2j)).conjugate()
    out = []
    for deg in range(0, 180, 7):
        a, b = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        k = size / abs(a * z1 + b * w)
        out.append((k * a) ** 2 + (k * b) ** 2)
    assert max(out) - min(out) < 1e-9
    return out[0]
