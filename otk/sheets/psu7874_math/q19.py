"""ข้อ 19 — row-equivalent augmented matrices have the same solutions: the second gives z = 2, y = 7, x = 4, and the first's rows then
give a = 15, b = 17, c = 11: 43.

The answer is a + b + c. ``M1`` is the first coefficient matrix and ``M2`` the second augmented matrix. ``solve`` solves the second
system exactly; ``check`` writes the first rows as combinations of the second rows with numpy."""

from fractions import Fraction

PARAMS = {'M1': ((1, 1, 2), (2, 1, 1), (0, 2, 1)), 'M2': ((1, 1, 2, 15), (0, 1, 3, 13), (0, 2, 1, 11))}
ANSWER = 43
VARIANTS = [{'M2': ((1, 1, 2, 10), (0, 1, 3, 13), (0, 2, 1, 11))}, {'M2': ((1, 1, 2, 15), (0, 1, 3, 4), (0, 2, 1, 3))}, {'M2': ((1, 1, 2, 1), (0, 1, 3, 1), (0, 2, 1, 1))}]


def solve(M1=((1, 1, 2), (2, 1, 1), (0, 2, 1)), M2=((1, 1, 2, 15), (0, 1, 3, 13), (0, 2, 1, 11))):
    M = [[Fraction(v) for v in row] for row in M2]
    for i in range(3):
        p = next(r for r in range(i, 3) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [a - M[r][i] * b for a, b in zip(M[r], M[i])]
    x = [M[i][3] for i in range(3)]
    v = sum(sum(c * xi for c, xi in zip(row, x)) for row in M1)
    return int(v) if v.denominator == 1 else float(v)


def check(M1=((1, 1, 2), (2, 1, 1), (0, 2, 1)), M2=((1, 1, 2, 15), (0, 1, 3, 13), (0, 2, 1, 11))):
    import numpy as np
    A2 = np.array(M2, dtype=float)
    total = 0.0
    for row in M1:
        coef = np.linalg.lstsq(A2[:, :3].T, np.array(row, dtype=float), rcond=None)[0]
        assert np.allclose(A2[:, :3].T @ coef, row)
        total += coef @ A2[:, 3]
    return int(round(total)) if abs(total - round(total)) < 1e-9 else total
