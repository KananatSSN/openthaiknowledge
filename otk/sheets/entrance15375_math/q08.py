"""ข้อ 8 — det(A − B) = 10x² + 24x − 20 = 44 gives x = −4; det A = −3 and det B = 78, so the value is 26.

``check`` tries whole numbers x and multiplies A⁻¹ by B."""
from fractions import Fraction
from math import isqrt

PARAMS = {'d': 44}
ANSWER = 26
VARIANTS = [{'d': 14}, {'d': -2}]


def solve(d=44):
    s = isqrt(576 + 40 * (20 + d))
    (x,) = [n // 20 for n in (-24 - s, -24 + s) if n % 20 == 0]
    a = (x + 1) * (2 * x + 3) - 18
    b = (2 - x) * (5 - 3 * x) + 6 * x
    return abs(Fraction(b, a))


def check(d=44):
    def det(m):
        return m[0][0] * m[1][1] - m[0][1] * m[1][0]
    for x in range(-50, 51):
        A, B = ((x + 1, 2), (9, 2 * x + 3)), ((2 - x, 3 * x), (-2, 5 - 3 * x))
        if det([[p - q for p, q in zip(r, s)] for r, s in zip(A, B)]) == d:
            k = Fraction(1, det(A))
            inv = ((k * A[1][1], -k * A[0][1]), (-k * A[1][0], k * A[0][0]))
            return abs(det([[sum(inv[i][j] * B[j][c] for j in range(2)) for c in range(2)] for i in range(2)]))
