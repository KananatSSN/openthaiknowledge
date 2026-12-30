"""ข้อ 27 — x² is 1/9, 1/25 or 1/49, so the sum is 1/3 + 1/5 + 1/7 = 71/105 and m + n = 176.

``check`` tests the fractions with denominators that divide 105; c lists the coefficients."""
from fractions import Fraction

PARAMS = {'c': (11025, 1891, 83)}
ANSWER = 176
VARIANTS = [{'c': (36, 49, 14)}]


def solve(c=(11025, 1891, 83)):
    # u³ − 83u² + 1891u − 11025 = 0 for u = 1/x²
    roots = [k for k in range(1, 106) if k ** 6 - c[2] * k ** 4 + c[1] * k * k - c[0] == 0]
    total = sum(Fraction(1, k) for k in roots)
    return total.numerator + total.denominator


def check(c=(11025, 1891, 83)):
    found = set()
    for q in range(1, 106):
        for p in range(1, 106):
            if c[0] * p ** 6 - c[1] * p ** 4 * q ** 2 + c[2] * p ** 2 * q ** 4 - q ** 6 == 0:
                found.add(Fraction(p, q))
    assert len(found) == 3
    s = sum(found)
    return s.numerator + s.denominator
