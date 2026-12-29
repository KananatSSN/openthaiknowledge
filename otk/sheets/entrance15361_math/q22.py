"""ข้อ 22 — AD = (n·AB + m·AC)/(m + n), so |AD|² has coefficients n², m² and ±2mn over (m + n)²; the sign drops out on squaring.

``check`` fits the coefficients to three triangles."""
from fractions import Fraction as F

PARAMS = {'m': 2, 'n': 1}
ANSWER = F(11, 27)
VARIANTS = [{'m': 1}, {'m': 3, 'n': 2}]


def solve(m=2, n=1):
    return F(n ** 4 + m ** 4 + 4 * m * m * n * n, (m + n) ** 4)


def check(m=2, n=1):
    def ad2(b, c):
        d = [p + F(m, m + n) * (q - p) for p, q in zip(b, c)]
        return d[0] ** 2 + d[1] ** 2
    a, b = ad2((1, 0), (0, 0)), ad2((0, 0), (1, 0))
    c = ad2((1, 0), (1, 5)) - a * 1 - b * 26
    return a * a + b * b + c * c
