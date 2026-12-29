"""ข้อ 10 — OY = 16b + k(6a − 2b) lies along a, so k = 8 and OY = 48a = (48/5) · 5a: k + r = 17.6.

The printed key gives 11, which needs OA = 16a. ``check`` intersects the lines in coordinates."""
from fractions import Fraction

PARAMS = {'m': 5}
ANSWER = 17.6
VARIANTS = [{'m': 16}]


def solve(m=5):
    k = 16 / 2
    return k + 6 * k / m


def check(m=5):
    a, b = (Fraction(1), Fraction(0)), (Fraction(1, 3), Fraction(2))
    A, B = (m * a[0], m * a[1]), (16 * b[0], 16 * b[1])
    d = (6 * a[0] - 2 * b[0], 6 * a[1] - 2 * b[1])
    # B + k·d = r·A
    det = -d[0] * A[1] + A[0] * d[1]
    k = (B[0] * A[1] - B[1] * A[0]) / det
    r = (d[1] * B[0] - d[0] * B[1]) / (-(d[0] * A[1] - d[1] * A[0]))
    assert (B[0] + k * d[0], B[1] + k * d[1]) == (r * A[0], r * A[1])
    return float(k + r)
