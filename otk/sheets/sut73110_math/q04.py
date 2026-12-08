"""ข้อ 4 — ∬_R x dA ระหว่าง y = A − x² (บน) และ y = x² + Bx (ล่าง) (A = 6, B = 4).

∫_{x₁}^{x₂} x(A − Bx − 2x²) dx between the roots x₁ = −3, x₂ = 1 equals −64/3.
``check`` integrates the double integral with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"A": 6.0, "B": 4.0}
ANSWER = -64 / 3
VARIANTS = [{"A": 8.0}, {"B": 2.0}, {"A": 2.0, "B": 0.0}]


def solve(A=6.0, B=4.0):
    d = math.sqrt(B * B + 8 * A)
    a, b = (-B - d) / 4, (-B + d) / 4

    def prim(x):
        return A * x * x / 2 - B * x ** 3 / 3 - x ** 4 / 2

    return prim(b) - prim(a)


def check(A=6.0, B=4.0):
    d = math.sqrt(B * B + 8 * A)
    a, b = (-B - d) / 4, (-B + d) / 4
    return gauss2(lambda x, y: x, a, b, lambda x: x * x + B * x, lambda x: A - x * x, n=16)
