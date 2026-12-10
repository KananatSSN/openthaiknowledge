"""ข้อ 1 — 2x − 3y − 3z = 7, x + 2y + 3z = 1, 3x − y − 4z = 4 by Gaussian elimination: x = 2, y = −2, z = 1.

The answer is (x, y, z). ``solve`` eliminates with partial pivoting by hand; ``check`` uses numpy's solver.
"""

import numpy as np

PARAMS = {"rhs": (7.0, 1.0, 4.0)}
A = ((2.0, -3.0, -3.0), (1.0, 2.0, 3.0), (3.0, -1.0, -4.0))
ANSWER = (2.0, -2.0, 1.0)
VARIANTS = [{"rhs": (1.0, 0.0, 0.0)}, {"rhs": (0.0, 6.0, -1.0)}, {"rhs": (-4.0, 5.0, 2.0)}]
TOL = 1e-9


def solve(rhs=(7.0, 1.0, 4.0)):
    m = [list(row) + [b] for row, b in zip(A, rhs)]
    for col in range(3):
        piv = max(range(col, 3), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        for r in range(col + 1, 3):
            f = m[r][col] / m[col][col]
            m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    x = [0.0, 0.0, 0.0]
    for r in (2, 1, 0):
        x[r] = (m[r][3] - sum(m[r][c] * x[c] for c in range(r + 1, 3))) / m[r][r]
    return tuple(x)


def check(rhs=(7.0, 1.0, 4.0)):
    return tuple(float(v) for v in np.linalg.solve(np.array(A), np.array(rhs)))
