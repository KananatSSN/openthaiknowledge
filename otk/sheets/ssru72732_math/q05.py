"""ข้อ 1.5 — ∫₀ᵇ∫₀ᵇ xy dx dy (b = 2) = (b²/2)² = 4.

The answer is the integral. ``check`` integrates by nested Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
ANSWER = 4.0
VARIANTS = [{"b": 1.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-12


def solve(b=2.0):
    return (b * b / 2) ** 2


def check(b=2.0):
    return gauss(lambda y: gauss(lambda x: x * y, 0.0, b), 0.0, b)
