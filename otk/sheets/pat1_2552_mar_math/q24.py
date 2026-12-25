"""ข้อ 24 — MN⃗ = (AB⃗ + AD⃗)/6 − AD⃗/5, so a + b = 1/6 + 1/6 − 1/5 = 2/15.

``m`` and ``n`` are the 1/5 and 1/6. ``check`` uses coordinates."""
from fractions import Fraction

PARAMS = {'m': Fraction(1, 5), 'n': Fraction(1, 6)}
ANSWER = Fraction(2, 15)
VARIANTS = [{'m': Fraction(1, 2)}, {'n': Fraction(1, 3)}, {'m': 0, 'n': Fraction(3, 4)}]


def solve(m, n):
    return 2 * n - m


def check(m, n):
    B, D = (5, 1), (2, 4)                                 # A is the origin
    x, y = n * (B[0] + D[0]) - m * D[0], n * (B[1] + D[1]) - m * D[1]
    w = B[0] * D[1] - B[1] * D[0]
    return Fraction(x * D[1] - y * D[0]) / w + Fraction(B[0] * y - B[1] * x) / w
