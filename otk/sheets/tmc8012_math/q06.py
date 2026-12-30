"""ข้อ 6 — A is symmetric, and 2A + 2I has a row of zeros: the determinant is 0.

``check`` computes the matrix; k is the 2 in 2I."""
PARAMS = {'k': 2}
ANSWER = 0
VARIANTS = [{'k': 3}]


def solve(k=2):
    # corners k, −2 and middle k − 2
    return (k - 2) * (k * k - 4)


def check(k=2):
    A = [[0, 0, -1], [0, -1, 0], [-1, 0, 0]]
    m = [[A[j][i] + A[i][j] + k * (i == j) for j in range(3)] for i in range(3)]
    return sum(m[0][j] * (m[1][(j + 1) % 3] * m[2][(j + 2) % 3] - m[1][(j + 2) % 3] * m[2][(j + 1) % 3]) for j in range(3))
