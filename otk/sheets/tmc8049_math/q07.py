"""ข้อ 7 — B turns the rows of C round: ABC = [[−1, 6], [−5, 20]] with determinant 10.

``check`` uses the sum of products of 2 × 2 minors; k is the entry 3 of C."""
PARAMS = {'k': 3}
ANSWER = 10
VARIANTS = [{'k': 1}]


def solve(k=3):
    # ABC = [[−1, k + 3], [−5, 3k + 11]]
    return -(3 * k + 11) + 5 * (k + 3)


def check(k=3):
    A, B, C = [[1, 1, 2], [3, 5, 8]], [[0, 0, 1], [0, 1, 0], [1, 0, 0]], [[-1, 2], [0, -1], [1, k]]
    AB = [[sum(A[i][n] * B[n][j] for n in range(3)) for j in range(3)] for i in range(2)]
    # Cauchy–Binet
    return sum((AB[0][i] * AB[1][j] - AB[0][j] * AB[1][i]) * (C[i][0] * C[j][1] - C[j][0] * C[i][1]) for i, j in ((0, 1), (0, 2), (1, 2)))
