"""ข้อ 21 — 2AB = I gives A⁻¹ = 2B, so X = 2BC = 2(1, 4, 5).

``check`` finds A by row operations on 2B and tests that AX = C."""
from fractions import Fraction

PARAMS = {'B': ((1, -1, 0), (0, 1, 2), (3, 0, 1)), 'C': (1, 0, 2)}
ANSWER = 20
VARIANTS = [{'C': (1, 1, 2)}, {'C': (3, 1, 0)}]


def solve(B=PARAMS['B'], C=(1, 0, 2)):
    return 2 * sum(b * c for row in B for b, c in zip(row, C))


def check(B=PARAMS['B'], C=(1, 0, 2)):
    m = [[Fraction(2 * x) for x in row] + [Fraction(i == j) for j in range(3)] for i, row in enumerate(B)]
    for i in range(3):
        p = next(r for r in range(i, 3) if m[r][i])
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(3):
            if r != i:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i])]
    A = [row[3:] for row in m]
    # AX = C by Cramer's rule

    def det(t):
        (a, b, c), (d, e, f), (g, h, i) = t
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return sum(det([[C[r] if c == k else A[r][c] for c in range(3)] for r in range(3)]) for k in range(3)) / det(A)
