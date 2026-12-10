"""ข้อ 11 — แยกเศษส่วนย่อยเป็น A/(x + α) + (Bx + C)/(x² + βx + γ): α = −2, β = 0, γ = 1, so α + β + γ = −1.

The cubic is (x − r)(x² + βx + γ) with r = 2. ``check`` divides the cubic by its real root with ``numpy.polydiv``.
"""

import numpy as np

PARAMS = {"r": 2.0, "beta": 0.0, "gamma": 1.0}
ANSWER = -1.0
VARIANTS = [{"r": 1.0}, {"beta": 2.0, "gamma": 5.0}, {"r": -3.0, "gamma": 4.0}]
TOL = 1e-9


def solve(r=2.0, beta=0.0, gamma=1.0):
    return -r + beta + gamma


def check(r=2.0, beta=0.0, gamma=1.0):
    cubic = np.polymul([1.0, -r], [1.0, beta, gamma])
    root = [z.real for z in np.roots(cubic) if abs(z.imag) < 1e-9][0]
    quad, _ = np.polydiv(cubic, [1.0, -root])
    return float(-root + quad[1] + quad[2])
