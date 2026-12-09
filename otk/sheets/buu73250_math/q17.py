"""ข้อ 17 — y″ − y′/x + (k/x²)y = 0 (k = 5), Cauchy–Euler: r(r − 1) − r + k = r² − 2r + k, roots 1 ± i√(k − 1) = 1 ± 2i:
y = x(c₁cos(2 ln x) + c₂sin(2 ln x)). The answer is (α, β) = (1, 2).

``check`` integrates with RK4 and reads α ± iβ off samples in ln x (buu73248 ``_euler``).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"k": 5.0}
ANSWER = (1.0, 2.0)
VARIANTS = [{"k": 2.0}, {"k": 10.0}, {"k": 17.0}]
TOL = 1e-6


def solve(k=5.0):
    return (1.0, math.sqrt(k - 1))


def check(k=5.0):
    z = max(exponents(-1.0, k), key=lambda z: z.imag)
    return (z.real, z.imag)
