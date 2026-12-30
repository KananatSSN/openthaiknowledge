"""ข้อ 12 — 36 · 18/3 = 216 and 216/81 = 2 2/3. The answer is the pair (numerator, denominator) of 8/3.

``check`` computes with diameters; h is the height of the cone."""
from fractions import Fraction

PARAMS = {'h': 18}
ANSWER = (8, 3)
VARIANTS = [{'h': 27}]


def solve(h=18):
    x = Fraction(36 * h, 3 * 81)
    return (x.numerator, x.denominator)


def check(h=18):
    x = Fraction(12, 18) ** 2 * Fraction(h, 3)
    return next((n, d) for d in range(1, 100) for n in range(1, 500) if x * d == n)

