"""ข้อ 18 — AX = I with X = [X₁ X₂ X₃], so A = X⁻¹ and det A = 1/det X = 1/(−8) = −1/8.

``cols`` are X₁, X₂, X₃. ``check`` inverts X by Gauss–Jordan, confirms AXᵢ = eᵢ, and takes det A."""
from fractions import Fraction

PARAMS = {'cols': ((1, 0, 5), (1, 2, 5), (1, 3, 1))}
ANSWER = Fraction(-1, 8)
VARIANTS = [{'cols': ((1, 0, 0), (2, 1, 0), (3, 4, 2))}, {'cols': ((2, 1, 0), (0, 1, 1), (1, 0, 3))},
            {'cols': ((1, 2, 3), (0, 1, 4), (5, 6, 0))}]


def det3(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1])
            - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
            + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0]))


def solve(cols=((1, 0, 5), (1, 2, 5), (1, 3, 1))):
    X = [[cols[j][i] for j in range(3)] for i in range(3)]
    d = det3(X)
    return Fraction(1, d) if d else None


def check(cols=((1, 0, 5), (1, 2, 5), (1, 3, 1))):
    X = [[Fraction(cols[j][i]) for j in range(3)] for i in range(3)]
    R = [row + [Fraction(int(i == j)) for j in range(3)] for i, row in enumerate(X)]
    for i in range(3):
        p = next(j for j in range(i, 3) if R[j][i] != 0)
        R[i], R[p] = R[p], R[i]
        R[i] = [v / R[i][i] for v in R[i]]
        for j in range(3):
            if j != i:
                R[j] = [u - R[j][i] * w for u, w in zip(R[j], R[i])]
    A = [row[3:] for row in R]
    for j in range(3):
        col = [sum(A[i][t] * X[t][j] for t in range(3)) for i in range(3)]
        assert col == [int(i == j) for i in range(3)]
    return det3(A)
