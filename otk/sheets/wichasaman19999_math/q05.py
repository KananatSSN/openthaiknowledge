"""ข้อ 5 — det(AB⁻¹) = det A/det B = 7/14 = 1/2.

The answer is det(AB⁻¹). ``check`` inverts B, multiplies, and takes the determinant of the product."""

from fractions import Fraction

PARAMS = {'A': ((2, 1), (3, 5)), 'B': ((4, 3), (-2, 2))}
ANSWER = Fraction(1, 2)
VARIANTS = [{'A': ((1, 2), (3, 4))}, {'B': ((1, 1), (1, 2))}, {'A': ((0, 3), (-1, 5)), 'B': ((2, 0), (7, -3))}]


def _det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def solve(A=PARAMS['A'], B=PARAMS['B']):
    return Fraction(_det(A), _det(B))


def check(A=PARAMS['A'], B=PARAMS['B']):
    d = Fraction(_det(B))
    inv = ((B[1][1] / d, -B[0][1] / d), (-B[1][0] / d, B[0][0] / d))
    prod = [[sum(A[i][k] * inv[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return _det(prod)
