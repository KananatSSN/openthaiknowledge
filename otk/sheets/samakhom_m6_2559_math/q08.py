"""ข้อ 8 — the eigenvalues must be in the ratio 1 : 2; [1 0; 0 3] has 1 : 3.

``ref`` is the diagonal of the given matrix (two different numbers). The answer lists the choices that are not of its kind. ``check``
compares trace²/determinant."""
from fractions import Fraction

PARAMS = {'ref': (1, 2)}
ANSWER = (4,)
VARIANTS = [{'ref': (1, 3)}, {'ref': (1, 4)}, {'ref': (10, 5)}]
CHOICES = (((4, 0), (0, 2)), ((1, 1), (0, 2)), ((1, 0), (0, Fraction(1, 2))), ((1, 0), (0, 3)))


def solve(ref):
    # all four are triangular with two different numbers on the diagonal
    ratio = lambda p, q: {Fraction(p) / q, Fraction(q) / p}
    return tuple(i for i, m in enumerate(CHOICES, 1) if ratio(m[0][0], m[1][1]) != ratio(*ref))


def check(ref):
    trace, det = ref[0] + ref[1], ref[0] * ref[1]
    return tuple(i for i, ((a, b), (c, d)) in enumerate(CHOICES, 1) if (a + d) ** 2 * det != trace ** 2 * (a * d - b * c))
