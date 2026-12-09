"""ข้อ 3 — หมุนพื้นที่ระหว่าง y = x⁶ + 1, y = 2 และแกน y รอบแกน x: washers π∫₀¹(4 − (x⁶ + 1)²)dx = π(3 − 1/13 − 2/7) = 240π/91.

The paper asks for the integral only; the answer records its value 240π/91. ``check`` uses shells in y with Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"n": 6}
ANSWER = 240 * math.pi / 91
VARIANTS = [{"n": 2}, {"n": 1}, {"n": 4}]
TOL = 1e-8
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(n=6):
    return math.pi * (3 - 1 / (2 * n + 1) - 2 / (n + 1))


def check(n=6):
    # shells about the x-axis: radius y, length x = (y − 1)^{1/n}; y − 1 = s^n smooths the root
    return gauss(lambda s: 2 * math.pi * (1 + s ** n) * s * n * s ** (n - 1), 0.0, 1.0, 64)
