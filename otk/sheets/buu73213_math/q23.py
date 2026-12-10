"""ข้อ 23 — พื้นที่ใต้ y = 1/x² บน [1, b] (b = 4): ∫₁ᵇ x^{−2}dx = 1 − 1/b = 3/4.

The answer is 3/4. ``check`` integrates by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0}
ANSWER = 0.75
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 1.5}]
TOL = 1e-10


def solve(b=4.0):
    return 1 - 1 / b


def check(b=4.0):
    return gauss(lambda x: x ** -2, 1.0, b, 64)
