"""ข้อ 39 — The first row less the last is 2x₃ = 4.

``check`` eliminates with fractions."""
from fractions import Fraction as F

PARAMS = {'r': 4}                               # the last number on the right
ANSWER = 2
VARIANTS = [{'r': 2}]


def solve(r=4):
    return (8 - r) / 2


def check(r=4):
    M = [[F(v) for v in row] for row in ((1, -1, 1, 1, 8), (1, 1, -1, 1, 6), (1, 1, -1, -1, 0), (1, -1, -1, 1, r))]
    for c in range(4):
        p = next(i for i in range(c, 4) if M[i][c])
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for i in range(4):
            if i != c:
                M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[c])]
    return float(M[2][4])
