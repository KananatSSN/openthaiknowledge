"""ข้อ 27 — A³ = abc·I = I, and det(A² + A + I) = (abc − 1)² = 0 (ก). The rows of B are R₁ + 2R₂ − 3R₃, 2R₂ and 3R₃, so
det B = 6 det A = 18, not −18: only ก.

``abc`` is the product, ``d`` is det A and ``claim`` the −18. ``check`` works with actual matrices."""
from fractions import Fraction

PARAMS = {'abc': 1, 'd': 3, 'claim': -18}
ANSWER = 'ก'
VARIANTS = [{'claim': 18}, {'abc': 2}, {'abc': 3, 'd': -3}]


def solve(abc, d, claim):
    return ('ก' if abc == 1 else '') + ('ข' if 6 * d == claim else '') or 'ไม่มี'


def check(abc, d, claim):
    R = range(3)
    det = lambda M: sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in R)
    first = True
    for a, b in ((1, 1), (2, 3), (Fraction(1, 5), 4)):
        A = ((0, 0, a), (b, 0, 0), (0, Fraction(abc) / (a * b), 0))
        S = [[sum(A[i][k] * A[k][j] for k in R) + A[i][j] + (i == j) for j in R] for i in R]
        first &= det(S) == 0
    p, q, r = (1, 2, 5), (0, d, 4), (0, 0, 1)            # determinant d
    q = tuple(u + 2 * v for u, v in zip(q, p))
    r = tuple(u - v for u, v in zip(r, p))
    assert det((p, q, r)) == d
    B = (tuple(x + 2 * y - 3 * z for x, y, z in zip(p, q, r)), tuple(2 * y for y in q), tuple(3 * z for z in r))
    return ('ก' if first else '') + ('ข' if det(B) == claim else '') or 'ไม่มี'
