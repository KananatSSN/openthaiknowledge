"""ข้อ 33 — det(BᵗCB⁻¹) = det C = −4, det A = 20 and det(CᵗAC) = 16·20 = 320.

``A`` is the matrix and ``v`` the −4. ``check`` uses a real C and B."""
PARAMS = {'A': ((-1, 2, -3), (2, 1, 1), (3, -1, 0)), 'v': -4}
ANSWER = 320
VARIANTS = [{'v': 3}, {'A': ((1, 0, 2), (0, 1, 0), (3, 0, 1))}, {'A': ((2, 1, 0), (0, 3, 1), (1, 0, 1)), 'v': -1}]


def solve(A, v):
    (a, b, c), (d, e, f), (g, h, i) = A
    return v * v * (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g))


def check(A, v):
    R = range(3)
    mul = lambda P, Q: [[sum(P[i][k] * Q[k][j] for k in R) for j in R] for i in R]
    flip = lambda P: [[P[j][i] for j in R] for i in R]
    det = lambda M: sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in R)
    C = mul([[1, 2, 0], [0, 1, 1], [0, 0, 1]], [[v, 0, 0], [1, 1, 0], [2, 1, 1]])
    B, inv = [[1, 1, 0], [0, 1, 0], [0, 2, 1]], [[1, -1, 0], [0, 1, 0], [0, -2, 1]]
    assert det(mul(mul(flip(B), C), inv)) == v
    return det(mul(mul(flip(C), A), C))
