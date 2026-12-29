"""ข้อ 3 — C₁₃ = −4 and C₂₃ = −6, so det B = −8 + 18 = 10.

``check`` solves B · B⁻¹ = I and takes the determinant of the inverse."""
from fractions import Fraction as F

PARAMS = {'row': (3, 2)}
ANSWER = 0.1
VARIANTS = [{'row': (2, 1)}, {'row': (1, 0)}]


def solve(row=(3, 2)):
    c13, c23 = -2 * 2 - 0 * 1, -(5 * 2 - 4 * 1)
    return F(1, c13 * row[1] - c23 * row[0])


def check(row=(3, 2)):
    A = ((5, 4, 6), (-2, 0, 7), (1, 2, 0))

    def cof(i, j):
        m = [[A[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
        return (-1) ** (i + j) * (m[0][0] * m[1][1] - m[0][1] * m[1][0])
    a, b, c, d = cof(0, 2), cof(1, 2), *row
    # columns of the inverse by elimination from the second equation
    def column(p, q):
        if d:
            x = F(p * d - q * b, a * d - b * c)
            return x, (q - c * x) / d
        x = F(q, c)
        return x, (p - a * x) / b
    (x, z), (y, w) = column(1, 0), column(0, 1)
    assert (a * x + b * z, c * x + d * z, a * y + b * w, c * y + d * w) == (1, 0, 0, 1)
    return x * w - y * z
