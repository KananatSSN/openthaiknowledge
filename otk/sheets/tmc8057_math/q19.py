"""ข้อ 19 — B = [[0, 0, 4], [2, 2, 0], [−1, 0, 0]], so A + B = [[1, 0, 4], [2, 4, 0], [−1, 0, 4]] with determinant 32.

``check`` multiplies elementary matrices; m is the multiplier 2 of the second step."""
PARAMS = {'m': 2, 'last': -1}
ANSWER = 32
VARIANTS = [{'last': 1}]


def solve(m=2, last=-1):
    # expand along the second column: 4(1 · 4 − 4 · last)
    return 4 * (4 - 4 * last)


def check(m=2, last=-1):
    def mul(p, q):
        return [[sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    A = [[1, 0, 0], [0, 2, 0], [0, 0, 4]]
    B = A
    for E in ([[0, 0, 1], [0, 1, 0], [1, 0, 0]], [[1, 0, 0], [0, 1, m], [0, 0, 1]], [[1, 0, 0], [0, 1, 0], [0, 0, last]]):
        B = mul(E, B)
    s = [[p + q for p, q in zip(a, b)] for a, b in zip(A, B)]
    return sum(s[0][j] * (s[1][(j + 1) % 3] * s[2][(j + 2) % 3] - s[1][(j + 2) % 3] * s[2][(j + 1) % 3]) for j in range(3))
