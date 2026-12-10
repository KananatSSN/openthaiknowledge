"""ข้อ 13 — A + B + C สำหรับ (x² + x + 4)/((x − 1)(x² + 1)): A = 3, B = −2, C = −1, so 0.

``check`` solves for A, B, C from values at three points with numpy.
"""

import numpy as np

from otk.sheets.sut72892_math._pf import decompose

PARAMS = {"num": (1.0, 1.0, 4.0), "r": 1.0, "beta": 0.0, "gamma": 1.0}
ANSWER = 0.0
VARIANTS = [{"num": (1.0, 9.0, -7.0), "r": 2.0}, {"num": (2.0, 0.0, 1.0)}, {"beta": 2.0, "gamma": 5.0}]
TOL = 1e-9


def solve(num=(1.0, 1.0, 4.0), r=1.0, beta=0.0, gamma=1.0):
    return sum(decompose(num, r, beta, gamma))


def check(num=(1.0, 1.0, 4.0), r=1.0, beta=0.0, gamma=1.0):
    xs = [r + 1.3, r - 2.1, r + 3.7]
    rows = [[x * x + beta * x + gamma, x * (x - r), x - r] for x in xs]
    rhs = [num[0] * x * x + num[1] * x + num[2] for x in xs]
    return float(sum(np.linalg.solve(np.array(rows), np.array(rhs))))
