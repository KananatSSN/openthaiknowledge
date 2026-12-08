"""ข้อ 12 — C + B − A: x² + 9x − 7 = A(x² + 1) + (Bx + C)(x − 2) gives A = 3, B = −2, C = 5, so 0.

``check`` solves for A, B, C from values at three points with numpy.
"""

import numpy as np

from ._pf import decompose

PARAMS = {"num": (1.0, 9.0, -7.0), "r": 2.0, "beta": 0.0, "gamma": 1.0}
ANSWER = 0.0
VARIANTS = [{"num": (2.0, 1.0, 3.0)}, {"r": 1.0}, {"num": (5.0, 13.0, 5.0), "beta": 4.0, "gamma": 5.0}]
TOL = 1e-9


def solve(num=(1.0, 9.0, -7.0), r=2.0, beta=0.0, gamma=1.0):
    a, b, c = decompose(num, r, beta, gamma)
    return c + b - a


def check(num=(1.0, 9.0, -7.0), r=2.0, beta=0.0, gamma=1.0):
    xs = [r + 1.3, r - 2.1, r + 3.7]
    rows = [[x * x + beta * x + gamma, x * (x - r), x - r] for x in xs]
    rhs = [num[0] * x * x + num[1] * x + num[2] for x in xs]
    a, b, c = np.linalg.solve(np.array(rows), np.array(rhs))
    return float(c + b - a)
