"""ข้อ 36 — the right side is [13 6; −8 7], X = [3 2; −3 1], det X = 9 and det(X + Xᵗ) = 11: 4·9·11 = 396.

``K`` is the first matrix. ``check`` multiplies everything out."""
from fractions import Fraction

PARAMS = {'K': ((1, -2), (4, 3))}
ANSWER = 396
VARIANTS = [{'K': ((5, -2), (0, 3))}, {'K': ((9, 2), (-8, -5))}, {'K': ((0, 0), (0, 0))}]


def solve(K):
    right = ((13, 6), (-8, 7))
    (a, b), (c, d) = [[Fraction(r - k, 4) for r, k in zip(p, q)] for p, q in zip(right, K)]
    return 4 * (a * d - b * c) * (4 * a * d - (b + c) ** 2)


def check(K):
    mul = lambda X, Y: [[sum(x * y for x, y in zip(row, col)) for col in zip(*Y)] for row in X]
    right = mul([[2, 1, -2], [0, 1, 3]], [[3, 2], [1, 4], [-3, 1]])
    X = [[Fraction(right[i][j] - K[i][j], 4) for j in (0, 1)] for i in (0, 1)]
    turned = [list(r) for r in zip(*X)]
    both = [[X[i][j] + turned[i][j] for j in (0, 1)] for i in (0, 1)]
    M = mul([[2 * v for v in row] for row in turned], both)
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]
