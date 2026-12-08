"""ข้อ 38 — 2x₁ + x₂ − x₃ = 6, 4x₁ − x₃ = 6, −8x₁ + 2x₂ + 2x₃ = −8 by Gaussian elimination without pivoting:
(x₁, x₂, x₃) = (1, 2, −2). ``check`` uses ``numpy.linalg.solve``.
"""

import numpy as np

A = ((2.0, 1.0, -1.0), (4.0, 0.0, -1.0), (-8.0, 2.0, 2.0))
PARAMS = {"b": (6.0, 6.0, -8.0)}
ANSWER = (1.0, 2.0, -2.0)
VARIANTS = [{"b": (1.0, 0.0, 0.0)}, {"b": (2.0, 3.0, 4.0)}, {"b": (0.0, -6.0, 8.0)}]


def solve(b=(6.0, 6.0, -8.0)):
    m = [list(row) + [v] for row, v in zip(A, b)]
    n = len(m)
    for k in range(n):
        for i in range(k + 1, n):
            factor = m[i][k] / m[k][k]
            m[i] = [x - factor * y for x, y in zip(m[i], m[k])]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return tuple(x)


def check(b=(6.0, 6.0, -8.0)):
    return tuple(float(v) for v in np.linalg.solve(np.array(A), np.array(b)))
