"""ข้อ 12 — B is Aᵀ with two rows swapped and the rows multiplied by 2, 8, 4: det B = −64 · 2 = −128.

``check`` builds B from a matrix with the given determinant."""
PARAMS = {'d': 2}
ANSWER = -1 / 128
VARIANTS = [{'d': 5}]


def solve(d=2):
    return -1 / (2 * 8 * 4 * d)


def check(d=2):
    def det(M):
        (a, b, c), (p, q, r), (x, y, z) = M
        return a * (q * z - r * y) - b * (p * z - r * x) + c * (p * y - q * x)
    A = [[d, 3, 1], [0, 1, 4], [0, 0, 1]]
    A[2] = [A[2][k] + 2 * A[0][k] + A[1][k] for k in range(3)]
    assert det(A) == d
    columns = list(zip(*A))
    B = [[2 * v for v in columns[0]], [8 * v for v in columns[2]], [4 * v for v in columns[1]]]
    return 1 / det(B)
