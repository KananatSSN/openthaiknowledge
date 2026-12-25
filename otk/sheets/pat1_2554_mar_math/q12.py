"""ข้อ 12 — 2x² − x = 3 with a whole x gives x = −1. B(A + A⁻¹) = 2I, det(A + A⁻¹) = 13/3 and det B = 4·3/13 = 12/13, in [0, 1].

``d`` is det A. ``check`` writes the matrices out."""
from fractions import Fraction

PARAMS = {'d': 3}
ANSWER = Fraction(12, 13)
VARIANTS = [{'d': 1}, {'d': 6}, {'d': 10}]


def whole(d):
    return next(x for x in range(-50, 51) if 2 * x * x - x == d)


def solve(d):
    t = 3 * whole(d)                                      # the trace; A⁻¹ = (tI − A)/d
    k, m = 1 - Fraction(1, d), Fraction(t, d)
    return 4 / (k * k * d + k * m * t + m * m)


def check(d):
    x = whole(d)
    A = ((2 * x, 1), (x, x))
    back = ((Fraction(x, d), Fraction(-1, d)), (Fraction(-x, d), Fraction(2 * x, d)))
    a, b, c, e = (A[i][j] + back[i][j] for i in (0, 1) for j in (0, 1))
    n = a * e - b * c
    B = ((2 * e / n, -2 * b / n), (-2 * c / n, 2 * a / n))
    assert B[0][0] * a + B[0][1] * c == 2 and B[0][0] * b + B[0][1] * e == 0
    return B[0][0] * B[1][1] - B[0][1] * B[1][0]
