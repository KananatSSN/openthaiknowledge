"""ข้อ 21 — the system gives x = 2, y = 3, z = 4; then 2a + 3b = 9 and 3b + 4c = 11 in positive whole numbers force b = 1, a = 3,
c = 2: a + b + c = 6.

The answer is a + b + c. ``solve`` eliminates exactly and steps b; ``check`` uses numpy and tries every a, b, c."""

from fractions import Fraction

PARAMS = {'rhs': (9, 11)}
ANSWER = 6
VARIANTS = [{'rhs': (12, 18)}, {'rhs': (7, 7)}, {'rhs': (11, 15)}]


def solve(rhs=(9, 11)):
    M = [[Fraction(v) for v in row] for row in ((1, 2, 3, 20), (2, 5, 8, 51), (3, 7, 2, 35))]
    for i in range(3):
        p = next(r for r in range(i, 3) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [a - M[r][i] * b for a, b in zip(M[r], M[i])]
    x, y, z = (M[i][3] for i in range(3))
    out = []
    for b in range(1, 100):
        a = (rhs[0] - b * y) / x
        c = (rhs[1] - b * y) / z
        if a > 0 and c > 0 and a.denominator == 1 and c.denominator == 1:
            out.append(int(a) + b + int(c))
    return out[0] if len(out) == 1 else None


def check(rhs=(9, 11)):
    import numpy as np
    x, y, z = np.linalg.solve([[1, 2, 3], [2, 5, 8], [3, 7, 2]], [20, 51, 35])
    out = [a + b + c for a in range(1, 50) for b in range(1, 50) for c in range(1, 50)
           if abs(a * x + b * y - rhs[0]) < 1e-9 and abs(b * y + c * z - rhs[1]) < 1e-9]
    return out[0] if len(out) == 1 else None
