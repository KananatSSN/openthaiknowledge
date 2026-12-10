"""ข้อ 15.2 — A = [[1, c], [0, −1]] (c = 2568): A² = I, so ⟨A⟩ = {I, A}.

The answer is the elements of ⟨A⟩ as row tuples. ``check`` multiplies powers with numpy until it returns to I.
"""

import numpy as np

PARAMS = {"c": 2568.0}
ANSWER = (((1.0, 0.0), (0.0, 1.0)), ((1.0, 2568.0), (0.0, -1.0)))
VARIANTS = [{"c": 0.0}, {"c": 1.0}, {"c": -3.5}]


def solve(c=2568.0):
    return (((1.0, 0.0), (0.0, 1.0)), ((1.0, c), (0.0, -1.0)))


def check(c=2568.0):
    A = np.array([[1.0, c], [0.0, -1.0]])
    out, P = [np.eye(2)], A.copy()
    while not np.allclose(P, np.eye(2)):
        out.append(P)
        P = P @ A
    return tuple(tuple(tuple(float(v) + 0.0 for v in row) for row in M) for M in out)
