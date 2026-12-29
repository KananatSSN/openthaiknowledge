"""ข้อ 43 — f = (x² − 4x + 7)(x − 1)(x + 1), whose x-term is 4x.

``check`` solves four linear equations for b, c, d, e."""
from fractions import Fraction as F

PARAMS = {'f2': 9}
ANSWER = 4
VARIANTS = [{'f2': 3}, {'f2': 6}]


def solve(f2=9):
    r = 2 - F(f2, 3)
    return -4 * r - 7 * (1 + r)


def check(f2=9):
    # powers of 2 + √3 i as p + q√3 i
    pw = [(1, 0)]
    for _ in range(4):
        p, q = pw[-1]
        pw.append((2 * p - 3 * q, p + 2 * q))
    M = [[F(pw[k][t]) for k in (3, 2, 1, 0)] + [F(-pw[4][t])] for t in (0, 1)]
    M += [[F(1)] * 4 + [F(-1)], [F(8), F(4), F(2), F(1), F(f2 - 16)]]
    for i in range(4):
        j = next(j for j in range(i, 4) if M[j][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for j in range(4):
            if j != i:
                M[j] = [x - M[j][i] * y for x, y in zip(M[j], M[i])]
    return M[2][4]
