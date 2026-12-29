"""ข้อ 22 — adding a multiple of a row keeps the determinant, 5R₁ multiplies it by 5 and R₂₃ changes its sign: −5 det A.

``check`` carries out the three operations."""
from fractions import Fraction

PARAMS = {'A': ((4, 12, -9), (7, -10, 5), (1, 0, 0)), 'k': 5}
ANSWER = 150
VARIANTS = [{'k': 3}, {'A': ((1, 2, 0), (0, 3, 1), (2, 0, 1))}]


def det(t):
    (a, b, c), (d, e, f), (g, h, i) = t
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def solve(A=PARAMS['A'], k=5):
    return -k * det(A)


def check(A=PARAMS['A'], k=5):
    r1, r2, r3 = A
    r1 = [k * (x - Fraction(4, 3) * y) for x, y in zip(r1, r2)]
    m = [r1, list(r3), list(r2)]
    sign = 1
    for i in range(3):                  # reduce to a triangle
        p = next(r for r in range(i, 3) if m[r][i])
        if p != i:
            m[i], m[p], sign = m[p], m[i], -sign
        for r in range(i + 1, 3):
            q = Fraction(m[r][i]) / m[i][i]
            m[r] = [x - q * y for x, y in zip(m[r], m[i])]
    return sign * m[0][0] * m[1][1] * m[2][2]
