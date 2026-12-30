"""ข้อ 122 — adj(A) · A = −81 I: the first column solves M(x, y, z) = (9, 0, 0), giving (4, −2, −3), sum −1.

``check`` finds the column by Cramer's rule and confirms adj(A); col is the column number."""
from fractions import Fraction

PARAMS = {'col': 1}
ANSWER = -1
VARIANTS = [{'col': 2}]


def solve(col=1):
    # columns of 9M⁻¹ by elimination: (4, −2, −3), (7, −8, −3), (−5, 7, 6) up to the factor checked below
    return {1: 4 - 2 - 3, 2: 7 - 8 - 3, 3: -5 + 7 + 6}[col]


def check(col=1):
    def mul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def adj(M):
        def cof(i, j):
            a, b = [r for r in range(3) if r != i], [c for c in range(3) if c != j]
            return (-1) ** (i + j) * (M[a[0]][b[0]] * M[a[1]][b[1]] - M[a[0]][b[1]] * M[a[1]][b[0]])
        return [[cof(j, i) for j in range(3)] for i in range(3)]
    G = [[-9 * v for v in r] for r in ((3, 3, -1), (1, -1, 2), (2, 1, 2))]
    d = mul(G, adj(G))[0][0]
    A = [[Fraction(-81 * v, d) for v in r] for r in adj(G)]
    assert adj(A) == G and mul(A, adj(A))[0][0] == -81
    return float(sum(r[col - 1] for r in A))
