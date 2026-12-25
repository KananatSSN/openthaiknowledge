"""ข้อ 36 — the cofactor C₁₃ = −14 over det A = −70 is 0.2.

``A`` is the matrix. ``check`` solves AX = (1, 0, 0) by elimination."""
from fractions import Fraction

PARAMS = {'A': ((1, 2, 4), (-3, 8, 0), (1, 2, -1))}
ANSWER = Fraction(1, 5)
VARIANTS = [{'A': ((1, 0, 2), (0, 1, 1), (3, 0, 1))}, {'A': ((2, 1, 0), (1, 1, 4), (0, 1, 1))}, {'A': ((1, 5, 0), (0, 1, 0), (0, 2, 1))}]


def solve(A):
    (a, b, c), (d, e, f), (g, h, i) = A
    minor = d * h - e * g
    return Fraction(minor, a * (e * i - f * h) - b * (d * i - f * g) + c * minor)


def check(A):
    M = [[Fraction(v) for v in r] + [Fraction(k == 0)] for k, r in enumerate(A)]
    for k in range(3):
        p = next(i for i in range(k, 3) if M[i][k])
        M[k], M[p] = M[p], M[k]
        M[k] = [v / M[k][k] for v in M[k]]
        M = [r if i == k else [u - r[k] * v for u, v in zip(r, M[k])] for i, r in enumerate(M)]
    return M[2][3]
