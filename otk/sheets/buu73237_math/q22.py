"""ข้อ 18 (digest 22) — ∫₁ᵇ 3x²/√(x³ − 1)dx (b = 3), improper at x = 1: lim 2√(x³ − 1)|_{1+ε}^{b} = 2√(b³ − 1) = 2√26, ลู่เข้า.

The answer is ("converges", 2√26). ``check`` substitutes x³ − 1 = s² (dx = 2s ds/(3x²)), which removes the singularity, and
integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 3.0}
ANSWER = ("converges", 2 * math.sqrt(26))
VARIANTS = [{"b": 2.0}, {"b": 5.0}, {"b": 1.5}]
TOL = 1e-9


def solve(b=3.0):
    return ("converges", 2 * math.sqrt(b ** 3 - 1))


def check(b=3.0):
    return ("converges", gauss(lambda s: 2.0, 0.0, math.sqrt(b ** 3 - 1)))
