"""ข้อ 19 — y_h ของ y″ + p y′ + q y = 0 (p = 3, q = 0): roots 0 and −3, y_h = c₁ + c₂e^{−3x}.

The answer is the sorted roots (−3, 0). ``check`` takes the eigenvalues of the companion matrix.
"""

import math

import numpy as np

PARAMS = {"p": 3.0, "q": 0.0}
ANSWER = (-3.0, 0.0)
VARIANTS = [{"q": 2.0}, {"p": -1.0, "q": -6.0}, {"p": 0.0, "q": -4.0}]


def solve(p=3.0, q=0.0):
    d = math.sqrt(p * p - 4 * q)
    return ((-p - d) / 2, (-p + d) / 2)


def check(p=3.0, q=0.0):
    return tuple(sorted(float(z.real) for z in np.linalg.eigvals(np.array([[0.0, 1.0], [-q, -p]]))))
