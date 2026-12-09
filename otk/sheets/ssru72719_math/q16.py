"""ข้อ 5 (digest 16) — ∫₁⁵f = 3, ∫₀⁴f = −4, ∫₀⁵f = 7: ∫₄⁵f = 7 − (−4) = 11, ∫₁⁴f = 3 − 11 = −8, so ∫₅⁴f + ∫₁⁴f = −11 − 8 = −19.

The answer is the value. ``check`` builds a witness f, constant on [0, 1], [1, 4] and [4, 5], whose integrals match the three
given ones (solving the 3×3 system with numpy), and integrates it by Gauss quadrature.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"I15": 3.0, "I04": -4.0, "I05": 7.0}
ANSWER = -19.0
VARIANTS = [{"I15": 0.0}, {"I04": 2.0}, {"I15": 1.0, "I04": 1.0, "I05": 1.0}]
TOL = 1e-9


def solve(I15=3.0, I04=-4.0, I05=7.0):
    i45 = I05 - I04
    i14 = I15 - i45
    return -i45 + i14


def check(I15=3.0, I04=-4.0, I05=7.0):
    # p, q, r = ∫ over [0, 1], [1, 4], [4, 5]:  q + r = I15, p + q = I04, p + q + r = I05
    p, q, r = np.linalg.solve(np.array([[0.0, 1, 1], [1, 1, 0], [1, 1, 1]]), np.array([I15, I04, I05]))

    def f(x):
        return p if x < 1 else (q / 3 if x < 4 else r)

    return gauss(f, 5.0, 4.0) + gauss(f, 1.0, 4.0)
