"""ข้อ 1 — x + y + z = 2, 2x + z = 4, x + 3y − z = −4 by row operations: x = 1, y = −1, z = 2.

The answer is (x, y, z). ``solve`` reduces the augmented matrix by hand (buu73225 ข้อ 1's elimination); ``check`` uses
numpy's solver.
"""

import numpy as np

PARAMS = {"rhs": (2.0, 4.0, -4.0)}
A = ((1.0, 1.0, 1.0), (2.0, 0.0, 1.0), (1.0, 3.0, -1.0))
ANSWER = (1.0, -1.0, 2.0)
VARIANTS = [{"rhs": (0.0, 1.0, 0.0)}, {"rhs": (3.0, 3.0, 3.0)}, {"rhs": (-1.0, 2.0, 5.0)}]
TOL = 1e-9


def solve(rhs=(2.0, 4.0, -4.0)):
    m = [list(row) + [b] for row, b in zip(A, rhs)]
    for col in range(3):
        piv = max(range(col, 3), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        for r in range(3):
            if r != col:
                f = m[r][col] / m[col][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[col])]
    return tuple(m[r][3] / m[r][r] for r in range(3))


def check(rhs=(2.0, 4.0, -4.0)):
    return tuple(float(v) for v in np.linalg.solve(np.array(A), np.array(rhs)))
