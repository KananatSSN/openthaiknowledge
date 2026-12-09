"""ข้อ 16 — A = [[−1, c], [0, 1]] (c = 1): A² = [[1, −c + c], [0, 1]] = I, so |⟨A⟩| = 2.

The answer is the order. ``check`` multiplies with numpy until I.
"""

import numpy as np

PARAMS = {"c": 1.0}
ANSWER = 2
VARIANTS = [{"c": 0.0}, {"c": 5.0}, {"c": -2.5}]


def solve(c=1.0):
    return 2


def check(c=1.0):
    A = np.array([[-1.0, c], [0.0, 1.0]])
    k, P = 1, A.copy()
    while not np.allclose(P, np.eye(2)):
        P, k = P @ A, k + 1
    return k
