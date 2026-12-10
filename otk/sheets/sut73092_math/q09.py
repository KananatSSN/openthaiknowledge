"""ข้อ 9 — ∫₀¹ ∫_y^{y^m} x y dx dy (m = 2) = ½(1/(2m + 2) − 1/4) = −1/24.

``check`` integrates numerically (Gauss–Legendre, exact for these polynomials).
"""

from otk.sheets._shared.calculus import gauss2

PARAMS = {"m": 2}
ANSWER = -1 / 24
VARIANTS = [{"m": 3}, {"m": 1}, {"m": 4}]


def solve(m=2):
    return (1 / (2 * m + 2) - 0.25) / 2


def check(m=2):
    return gauss2(lambda y, x: x * y, 0.0, 1.0, lambda y: y, lambda y: y ** m, n=12)
