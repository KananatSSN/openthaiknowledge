"""ข้อ 4 — the right half is A⁻¹, so (x, y, z) = A⁻¹(2, 1, 0) = (1, −2, 7).

``check`` finds A from A⁻¹ and solves the system by Cramer's rule."""
from fractions import Fraction

INV = ((1, -1, 1), (0, -2, 1), (2, 3, 0))
PARAMS = {'inv': INV, 'right': (2, 1, 0)}
ANSWER = 6
VARIANTS = [{'right': (1, 1, 1)}, {'right': (0, 3, -1)}]


def det(t):
    (a, b, c), (d, e, f), (g, h, i) = t
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(inv=INV, right=(2, 1, 0)):
    return sum(a * b for row in inv for a, b in zip(row, right))


def check(inv=INV, right=(2, 1, 0)):
    d = det(inv)

    def cofactor(i, j):
        m = [[inv[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
        return (-1) ** (i + j) * (m[0][0] * m[1][1] - m[0][1] * m[1][0])
    A = [[Fraction(cofactor(j, i), d) for j in range(3)] for i in range(3)]
    return sum(det([[right[r] if c == k else A[r][c] for c in range(3)] for r in range(3)]) for k in range(3)) / det(A)
