"""ข้อ 16 — พื้นที่ระหว่าง x = c − y² และ x = y − 1 (c = 1): they meet where y² + y − (c + 1) = 0, y = −2, 1;
∫₋₂¹((c − y²) − (y − 1))dy = 9/2.

The answer is 9/2. ``check`` finds the meeting points by numpy's roots and integrates by Gauss quadrature.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 1.0}
ANSWER = 4.5
VARIANTS = [{"c": 5.0}, {"c": 0.0}, {"c": 11.0}]
TOL = 1e-9


def solve(c=1.0):
    d = math.sqrt(1 + 4 * (c + 1))
    return d ** 3 / 6                      # ∫ between the roots of −(y² + y − (c + 1)) is (Δ)^{3/2}/6


def check(c=1.0):
    lo, hi = sorted(float(r) for r in np.roots([1.0, 1.0, -(c + 1)]))
    return gauss(lambda y: (c - y * y) - (y - 1), lo, hi)
