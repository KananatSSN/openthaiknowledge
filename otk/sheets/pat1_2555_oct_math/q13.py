"""ข้อ 13 — det(adj A) = (det A)², not the cube: wrong. A² = 2A with det A ≠ 0 gives A = 2I and det A = 8, not 2: wrong.

(ก) has the power ``e`` and (ข) the value ``v``. The answer is (ก, ข). ``check`` computes cofactors."""
PARAMS = {'e': 3, 'v': 2}
ANSWER = (False, False)
VARIANTS = [{'e': 2}, {'v': 8}, {'e': 2, 'v': 8}]


def solve(e, v):
    return e == 2, v == 2 ** 3


def check(e, v):
    R = range(3)
    minor = lambda M, i, j: (M[(i + 1) % 3][(j + 1) % 3] * M[(i + 2) % 3][(j + 2) % 3]
                             - M[(i + 1) % 3][(j + 2) % 3] * M[(i + 2) % 3][(j + 1) % 3])
    det = lambda M: sum(M[0][j] * minor(M, 0, j) for j in R)
    first = True
    for M in ([[1, 2, 0], [0, 1, 3], [2, 0, 1]], [[2, 0, 1], [1, 1, 0], [0, 3, 1]]):
        first &= det(M) ** e == det([[minor(M, j, i) for j in R] for i in R])
    two = [[2 * (i == j) for j in R] for i in R]
    assert [[sum(two[i][k] * two[k][j] for k in R) for j in R] for i in R] == [[2 * x for x in row] for row in two]
    return first, det(two) == v
