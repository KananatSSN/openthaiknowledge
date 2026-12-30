"""ข้อ 30 — λ² − 4λ + 8 = 0 has the roots 2 ± 2i, both eigenvalues of A, so det A = 8 and det(adj 2A) = det 2A = 32.

``check`` builds matrices that satisfy the equation; q is the 2 in 4(A − 2I)."""
from fractions import Fraction

PARAMS = {'q': 2}
ANSWER = 32
VARIANTS = [{'q': 5}]


def solve(q=2):
    return 4 * 4 * q


def check(q=2):
    values = set()
    for a in range(-6, 7):
        for b in (1, 2, -3, 5):
            # A not a multiple of I: A² − 4A + 4qI = 0 forces d = 4 − a and c from the first entry
            d = 4 - a
            c = Fraction(-(a * a - 4 * a + 4 * q), b)
            square = (a * a + b * c, a * b + b * d, c * a + d * c, c * b + d * d)
            assert square == (4 * (a - q), 4 * b, 4 * c, 4 * (d - q))
            p, r, s, t = 2 * d, -2 * b, -2 * c, 2 * a
            values.add(p * t - r * s)
    assert len(values) == 1
    return int(values.pop())
