"""ข้อ 19 — cofactors Cᵢⱼ = (−1)^(i+j)Mᵢⱼ; det C = 25 = (det A)², so det A = 5. Row 1 of adj A is (C₁₁, C₂₁, C₃₁) =
(1, −3, 5), so b₁₁ + b₁₂ + b₁₃ = (1 − 3 + 5)/5 = 3/5.

``M`` is the matrix of minors. ``check`` rebuilds A itself (A = det A · (adj A)⁻¹), confirms its minors are M, and
inverts A by Gauss–Jordan."""
import math
from fractions import Fraction

PARAMS = {'M': ((1, -1, 2), (3, 2, -4), (5, 1, 3))}
ANSWER = Fraction(3, 5)
VARIANTS = [{'M': ((1, -1, -1), (1, 2, -1), (1, 2, 2))}, {'M': ((1, -6, -2), (2, 1, -4), (6, 3, 1))},
            {'M': ((8, 4, 1), (3, 12, 3), (-2, -1, 5))}]


def det3(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1])
            - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
            + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0]))


def solve(M=((1, -1, 2), (3, 2, -4), (5, 1, 3))):
    C = [[(-1) ** (i + j) * M[i][j] for j in range(3)] for i in range(3)]
    d2 = det3(C)                       # det(cofactor matrix) = (det A)²
    d = math.isqrt(d2)
    if d * d != d2 or d == 0:
        return None
    return Fraction(C[0][0] + C[1][0] + C[2][0], d)


def gauss_inverse(X):
    n = len(X)
    A = [[Fraction(v) for v in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(X)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i] != 0)
        A[i], A[p] = A[p], A[i]
        A[i] = [v / A[i][i] for v in A[i]]
        for r in range(n):
            if r != i:
                A[r] = [a - A[r][i] * b for a, b in zip(A[r], A[i])]
    return [row[n:] for row in A]


def check(M=((1, -1, 2), (3, 2, -4), (5, 1, 3))):
    adj = [[(-1) ** (i + j) * M[j][i] for j in range(3)] for i in range(3)]
    for d in range(1, 1000):
        A = [[d * v for v in row] for row in gauss_inverse(adj)]
        if det3(A) == d:
            break
    else:
        return None
    minors = [[A[(i + 1) % 3][(j + 1) % 3] * A[(i + 2) % 3][(j + 2) % 3]
               - A[(i + 1) % 3][(j + 2) % 3] * A[(i + 2) % 3][(j + 1) % 3] for j in range(3)] for i in range(3)]
    # the cyclic form gives (−1)^(i+j)·minor; undo the sign
    minors = [[(-1) ** (i + j) * minors[i][j] for j in range(3)] for i in range(3)]
    assert minors == [list(r) for r in M]
    return sum(gauss_inverse(A)[0])
