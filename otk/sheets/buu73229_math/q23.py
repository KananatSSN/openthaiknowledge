"""ข้อ 23 — x − y + 2z − w = −8, 2x − 2y + 3z − 3w = −20, x + y + z = −2, x − y + 4z + 3w = 4: x = −7, y = 3, z = 2, w = 2.

The answer is (x, y, z, w). ``solve`` uses Gauss–Jordan elimination with partial pivoting by hand; ``check`` numpy's solver.
"""

import numpy as np

PARAMS = {"rhs": (-8.0, -20.0, -2.0, 4.0)}
A = ((1.0, -1.0, 2.0, -1.0), (2.0, -2.0, 3.0, -3.0), (1.0, 1.0, 1.0, 0.0), (1.0, -1.0, 4.0, 3.0))
ANSWER = (-7.0, 3.0, 2.0, 2.0)
VARIANTS = [{"rhs": (1.0, 0.0, 0.0, 0.0)}, {"rhs": (0.0, 1.0, 2.0, 3.0)}, {"rhs": (5.0, -1.0, 4.0, 0.0)}]
TOL = 1e-9


def solve(rhs=(-8.0, -20.0, -2.0, 4.0)):
    n = 4
    m = [list(row) + [b] for row, b in zip(A, rhs)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        for r in range(n):
            if r != col:
                f = m[r][col] / m[col][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    return tuple(m[r][n] / m[r][r] for r in range(n))


def check(rhs=(-8.0, -20.0, -2.0, 4.0)):
    return tuple(float(v) for v in np.linalg.solve(np.array(A), np.array(rhs)))
