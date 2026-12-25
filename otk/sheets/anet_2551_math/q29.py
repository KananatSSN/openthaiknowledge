"""ข้อ 29 — C₂₂ = 4x − (1 − x) = 14 gives x = 3, det A = 6 and det(adj A) = 6² = 36.

``c`` is the 14. ``check`` writes out the adjugate."""
from fractions import Fraction

PARAMS = {'c': 14}
ANSWER = 36
VARIANTS = [{'c': 4}, {'c': 9}, {'c': -1}]


def solve(c):
    x = Fraction(c + 1, 5)
    # det A = 2(0 − 2) − x(−2x − (1 − x)) + 1·(−2)
    return (x * x + x - 6) ** 2


def check(c):
    x = Fraction(c + 1, 5)
    A = ((2, x, 1), (-1, 0, 1), (1 - x, 2, 2 * x))

    def cof(i, j):
        r, s = [k for k in range(3) if k != i], [k for k in range(3) if k != j]
        return (-1) ** (i + j) * (A[r[0]][s[0]] * A[r[1]][s[1]] - A[r[0]][s[1]] * A[r[1]][s[0]])
    assert cof(1, 1) == c
    (a, b, d), (e, f, g), (h, i, j) = [[cof(k, m) for k in range(3)] for m in range(3)]
    return a * (f * j - g * i) - b * (e * j - g * h) + d * (e * i - f * h)
