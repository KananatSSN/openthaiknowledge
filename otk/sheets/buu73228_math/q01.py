"""ข้อ 1.1 — 3x − 2y − 7z = 7, x − 3y + z = −1, 2x + y + 2z = −2 by row operations: x = 0, y = 0, z = −1.

The answer is (x, y, z), or "no solution" / "infinitely many". ``solve`` row-reduces with fractions; ``check`` uses numpy ranks."""

from fractions import Fraction

PARAMS = {'A': ((3, -2, -7), (1, -3, 1), (2, 1, 2)), 'rhs': (7, -1, -2)}
ANSWER = (0, 0, -1)
VARIANTS = [{'rhs': (-2, -2, 5)}, {'rhs': (12, 1, 1)}, {'A': ((1, 1, 1), (1, 2, 3), (2, 3, 4)), 'rhs': (1, 2, 3)}]


def solve(A=((3, -2, -7), (1, -3, 1), (2, 1, 2)), rhs=(7, -1, -2)):
    rows = [[Fraction(v) for v in r] + [Fraction(b)] for r, b in zip(A, rhs)]
    n, piv, r = 3, [], 0
    for c in range(n):
        k = next((i for i in range(r, 3) if rows[i][c] != 0), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(3):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    if any(all(v == 0 for v in row[:n]) and row[n] != 0 for row in rows):
        return "no solution"
    if len(piv) < n:
        return "infinitely many"
    return tuple(int(rows[i][n]) if rows[i][n].denominator == 1 else float(rows[i][n]) for i in range(n))


def check(A=((3, -2, -7), (1, -3, 1), (2, 1, 2)), rhs=(7, -1, -2)):
    import numpy as np
    M = np.array(A, float)
    Mb = np.column_stack([M, np.array(rhs, float)])
    r1, r2 = np.linalg.matrix_rank(M), np.linalg.matrix_rank(Mb)
    if r1 < r2:
        return "no solution"
    if r1 < 3:
        return "infinitely many"
    x = np.linalg.solve(M, np.array(rhs, float))
    return tuple(int(round(v)) if abs(v - round(v)) < 1e-9 else float(v) for v in x)
