"""ข้อ 2 — ∫₋₂² f, f = 2x − 1 (x ≤ c), x² (x > c) with c = 1: [x² − x]₋₂¹ + [x³/3]₁² = −6 + 7/3 = −11/3.

The answer is −11/3. ``check`` integrates each piece by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 1.0}
ANSWER = -11 / 3
VARIANTS = [{"c": 0.0}, {"c": -1.0}, {"c": 1.5}]
TOL = 1e-10


def solve(c=1.0):
    return (c * c - c) - (4 + 2) + (8 - c ** 3) / 3


def check(c=1.0):
    return gauss(lambda x: 2 * x - 1, -2.0, c) + gauss(lambda x: x * x, c, 2.0)
