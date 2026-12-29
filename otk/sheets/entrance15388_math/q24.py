"""ข้อ 24 — 2(x + 2y) = −4 gives z = 5; then x + 3y = 7, y = 9 and x = −20.

``check`` uses Cramer's rule."""
PARAMS = {'d': 1}
ANSWER = -20
VARIANTS = [{'d': 3}, {'d': -4}]


def solve(d=1):
    z = d + 4
    y = 2 * z - 3 + 2
    return -2 - 2 * y


def check(d=1):
    M, v = ((2, 4, 1), (1, 2, 0), (-1, -3, 2)), (d, -2, 3)

    def det(N):
        return sum(N[0][j] * (N[1][(j + 1) % 3] * N[2][(j + 2) % 3] - N[1][(j + 2) % 3] * N[2][(j + 1) % 3]) for j in range(3))
    return det([(v[i],) + M[i][1:] for i in range(3)]) / det(M)
