"""ข้อ 28 — v = x + 3u − 2, y = 4 − 8u and x = 5u − 5/2 turn the last equation into 24u − 11 = 1.

``check`` eliminates with fractions."""
from fractions import Fraction as F

PARAMS = {'r': 1}                               # the last number on the right
ANSWER = 0.5
VARIANTS = [{'r': 13}]


def solve(r=1):
    return (r + 11) / 24


def check(r=1):
    M = [[F(v) for v in row] for row in ((2, 1, -2, 0, -1), (1, 0, 3, -1, 2), (-2, 1, 2, 2, 0), (1, -1, 3, 1, r))]
    for c in range(4):
        p = next(i for i in range(c, 4) if M[i][c])
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for i in range(4):
            if i != c:
                M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[c])]
    return float(M[2][4])
