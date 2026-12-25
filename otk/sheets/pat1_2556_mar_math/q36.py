"""ข้อ 36 — 4d = a₅ − a₁ = b₅ − b₂ = 3e. The fraction is (2e + 5e)/(2d) = 7e/(2d) = 7·4/(2·3) = 14/3: 196 + 9 = 205.

a₁ = b₂ and a₅ = b_``match``. ``check`` uses actual sequences."""
from fractions import Fraction

PARAMS = {'match': 5}
ANSWER = 205
VARIANTS = [{'match': 4}, {'match': 6}, {'match': 3}]


def solve(match):
    r = Fraction(7, 2) * Fraction(4, match - 2)
    return r.numerator ** 2 + r.denominator ** 2


def check(match):
    out = set()
    for start, e in ((10, 3), (7, 2), (100, -5)):
        b = [Fraction(start + e * k) for k in range(6)]
        first, last = b[1], b[match - 1]
        a = [first + (last - first) * Fraction(k, 4) for k in range(5)]
        out.add(((b[5] - b[3]) + (b[5] - b[0])) / (a[3] - a[1]))
    r, = out
    return r.numerator ** 2 + r.denominator ** 2
