"""ข้อ 22 — the minor of the transpose is the same, and doubling a 3 × 3 determinant gives 2³ · 5.

``check`` uses a matrix with that minor."""
PARAMS = {'m': 5, 'k': 2}
ANSWER = 40
VARIANTS = [{'k': 3}, {'m': 7}]


def solve(m=5, k=2):
    return k ** 3 * m


def check(m=5, k=2):
    A = ((1, 0, 9, 0), (2, 7, 1, 8), (0, 1, 4, 0), (3, 2, 6, m))

    def minor(M, r, c):
        N = [[v for j, v in enumerate(row, 1) if j != c] for i, row in enumerate(M, 1) if i != r]
        return sum(N[0][j] * (N[1][(j + 1) % 3] * N[2][(j + 2) % 3] - N[1][(j + 2) % 3] * N[2][(j + 1) % 3]) for j in range(3))
    assert minor(A, 2, 3) == m
    return minor([[k * A[j][i] for j in range(4)] for i in range(4)], 3, 2)
