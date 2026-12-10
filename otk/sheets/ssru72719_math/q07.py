"""ข้อ 1.7 — k/(x² − 4) = A/(x − 2) + B/(x + 2) (k = 4): A = k/4 = 1, B = −k/4 = −1, so 4(A − B) = 2k = 8.

The answer is 4(A − B). ``check`` fits A and B by least squares at sample points (numpy).
"""

import numpy as np

PARAMS = {"k": 4.0}
ANSWER = 8.0
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 10.0}]
TOL = 1e-9


def solve(k=4.0):
    return 4 * (k / 4 - (-k / 4))


def check(k=4.0):
    xs = [0.3, 1.1, 3.5, -0.7, 5.0]
    (A, B), *_ = np.linalg.lstsq(np.array([[1 / (x - 2), 1 / (x + 2)] for x in xs]), np.array([k / (x * x - 4) for x in xs]), rcond=None)
    return float(4 * (A - B))
