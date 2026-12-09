"""ข้อ 16 — f = 2x² + a (x < −1), x + 1 (−1 ≤ x < 1), bx + a (x ≥ 1), continuous: at −1, 2 + a = 0 so a = −2; at 1, 2 = b + a so b = 4:
a + b = 2.

The answer is a + b. ``check`` solves the two matching conditions as a linear system (numpy) from values of the pieces.
"""

import numpy as np

PARAMS = {"m": 1.0}
ANSWER = 2.0
VARIANTS = [{"m": 2.0}, {"m": 0.0}, {"m": -1.0}]
TOL = 1e-9


def solve(m=1.0):
    """The middle piece mx + 1: a = (1 − m) − 2, b = (m + 1) − a."""
    a = (1 - m) - 2
    b = (m + 1) - a
    return a + b


def check(m=1.0):
    def mid(x):
        return m * x + 1

    # 2(−1)² + a = mid(−1);  b·1 + a = mid(1)
    a, b = np.linalg.solve(np.array([[1.0, 0.0], [1.0, 1.0]]), np.array([mid(-1.0) - 2.0, mid(1.0)]))
    return float(a + b)
