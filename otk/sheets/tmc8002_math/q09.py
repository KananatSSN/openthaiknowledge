"""ข้อ 9 — det A⁻¹ = 2, so det A = 0.5, adj A = 0.5A⁻¹ and det(adj A) = 0.25: the second and fourth hold.

``check`` inverts the matrix by elimination; d is the number claimed for det(adj A)."""
from fractions import Fraction

PARAMS = {'d': 4}
ANSWER = 2
VARIANTS = [{'d': 0.25}]


def solve(d=4):
    return 2 + (d == 0.25)


def check(d=4):
    inv = [[1, 0, -2], [-2, 1, 0], [-1, 1, 0]]

    def det(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    M = [[Fraction(v) for v in row] + [Fraction(i == j) for j in range(3)] for i, row in enumerate(inv)]
    for i in range(3):
        j = next(k for k in range(i, 3) if M[k][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(3):
            if k != i:
                M[k] = [v - M[k][i] * w for v, w in zip(M[k], M[i])]
    A = [row[3:] for row in M]
    adj = [[A[(j + 1) % 3][(i + 1) % 3] * A[(j + 2) % 3][(i + 2) % 3] - A[(j + 1) % 3][(i + 2) % 3] * A[(j + 2) % 3][(i + 1) % 3]
            for j in range(3)] for i in range(3)]
    return sum((det(A) == 2, adj == [[Fraction(v, 2) for v in row] for row in inv], det(adj) == d,
                det([list(r) for r in zip(*A)]) == Fraction(1, 2)))
