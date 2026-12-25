"""ข้อ 12 — 2Aᵗ = [0 0; 2 2], C² = [1 −3; 0 4], BC² = [1 1; 0 0] and BᵗC = [1 −1; 1 −1]: the sum [2 0; 3 1] has determinant 2.

``A``, ``B``, ``C`` are the matrices. ``check`` follows the two unit vectors."""
PARAMS = {'A': ((0, 1), (0, 1)), 'B': ((1, 1), (0, 0)), 'C': ((1, -1), (0, 2))}
ANSWER = 2
VARIANTS = [{'A': ((1, 2), (3, 4))}, {'B': ((2, 0), (1, 1))}, {'C': ((0, 1), (1, 3))}]


def solve(A, B, C):
    R = (0, 1)
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in R) for j in R] for i in R]
    flip = lambda X: [[X[j][i] for j in R] for i in R]
    P, Q = mul(B, mul(C, C)), mul(flip(B), C)
    M = [[2 * A[j][i] + P[i][j] + Q[i][j] for j in R] for i in R]
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def check(A, B, C):
    go = lambda X, v: (X[0][0] * v[0] + X[0][1] * v[1], X[1][0] * v[0] + X[1][1] * v[1])
    back = lambda X, v: (X[0][0] * v[0] + X[1][0] * v[1], X[0][1] * v[0] + X[1][1] * v[1])      # the transpose

    def image(v):
        parts = (back(A, (2 * v[0], 2 * v[1])), go(B, go(C, go(C, v))), back(B, go(C, v)))
        return tuple(map(sum, zip(*parts)))
    (a, c), (b, d) = image((1, 0)), image((0, 1))
    return a * d - b * c
