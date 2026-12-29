"""ข้อ 12 — R₂ − R₁ and R₃ − R₁ give a = −3, b = −1, c = 5; det X = 12, so det(2Xᵗ) = 8·12 = 96.

The augmented column is (d1, d2, d3). ``check`` solves the system and reads a, b, c from the solution."""

PARAMS = {'d1': -3, 'd2': -4, 'd3': 2}
ANSWER = 96
VARIANTS = [{'d1': 1}, {'d2': 5, 'd3': 0}, {'d1': 2, 'd2': 7, 'd3': -1}]


def det(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(d1=-3, d2=-4, d3=2):
    a, b, c = d1, d2 - d1, d3 - d1
    return 8 * det(((1, 1, 1), (1, a, b), (1, c, 0)))


def check(d1=-3, d2=-4, d3=2):
    M, rhs = ((1, 1, -1), (1, 2, -2), (1, 1, 0)), (d1, d2, d3)
    x, y, z = (det([[rhs[i] if j == k else M[i][j] for j in range(3)] for i in range(3)]) / det(M)
               for k in range(3))
    a, b, c = x + y - z, y - z, z                # the rows of the reduced matrix
    X2t = [[2, 2, 2], [2, 2 * a, 2 * c], [2, 2 * b, 0]]
    return det(X2t)
