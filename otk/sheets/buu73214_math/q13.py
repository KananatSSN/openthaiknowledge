"""ข้อ 13 — พื้นที่ระหว่าง y = x² − 1 (ล่าง) กับ y = x + 5 (บน): they meet where x² − x − 6 = 0, x = −2, 3, and the area
between a line and the parabola y = x² + … is (Δx)³/6 = 125/6.

The answer is 125/6. ``check`` finds the meeting points with numpy and integrates the gap by Gauss quadrature.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"m": 1.0, "c": 5.0, "d": -1.0}
ANSWER = 125 / 6
VARIANTS = [{"m": 0.0}, {"c": 2.0}, {"m": -2.0, "d": 0.0}]
TOL = 1e-9


def solve(m=1.0, c=5.0, d=-1.0):
    """Line y = m x + c over parabola y = x² + d."""
    return (m * m + 4 * (c - d)) ** 1.5 / 6


def check(m=1.0, c=5.0, d=-1.0):
    lo, hi = sorted(float(z.real) for z in np.roots([1.0, -m, d - c]))
    return gauss(lambda x: m * x + c - (x * x + d), lo, hi)

