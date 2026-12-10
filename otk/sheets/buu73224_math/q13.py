"""ข้อ 13 — f = 6x − 2 (x ≤ 1), c (1 < x ≤ 3), 3x² + 1 (x > 3), c = 5: ∫₀²f = ∫₀¹(6x − 2) + ∫₁²c = 1 + 5 = 6.

The answer is 6. ``check`` integrates the piecewise f by Gauss quadrature on [0, 1] and [1, 2].
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 5.0}
ANSWER = 6.0
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 10.0}]
TOL = 1e-10


def solve(c=5.0):
    return 1 + c


def check(c=5.0):
    def f(x):
        if x <= 1:
            return 6 * x - 2
        return c if x <= 3 else 3 * x * x + 1

    return gauss(f, 0.0, 1.0) + gauss(f, 1.0, 2.0)
