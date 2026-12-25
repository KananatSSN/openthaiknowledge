"""ข้อ 16 — both determinants are (b − a)(c − a)(c − b), so det B = det A: choice 1.

``abc`` is a sample of distinct positive values. The answer lists the choices that hold for it; the others also hold only
when abc = 1. ``check`` expands both determinants."""
from fractions import Fraction

PARAMS = {'abc': (2, 3, 5)}
ANSWER = (1,)
VARIANTS = [{'abc': (1, 2, 4)}, {'abc': (Fraction(1, 2), Fraction(2, 3), 3)}, {'abc': (7, 1, 3)}]


def solve(abc):
    a, b, c = abc
    return (1, 3, 4, 5) if a * b * c == 1 else (1,)


def check(abc):
    a, b, c = (Fraction(v) for v in abc)

    def det(M):
        return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    A = det([[t, t * t, 1] for t in (a, b, c)])
    B = det([[1, 1, 1], [a, b, c], [b * c, c * a, a * b]])
    p = a * b * c
    right = (A, -A, float(p) ** 0.5 * float(A), p * A, p * p * A)
    return tuple(i for i, r in enumerate(right, 1) if abs(float(r) - float(B)) < 1e-9)
