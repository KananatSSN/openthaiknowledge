"""ข้อ 21 — within the same 60° the regions are proportional to 6² − 4² = 20 and 10² − 8² = 36: 5 : 9.

The answer is (A, B) in lowest terms. ``check`` integrates the sector numerically."""

from fractions import Fraction

PARAMS = {'A': (4, 6), 'B': (8, 10), 'deg': 60}
ANSWER = (5, 9)
VARIANTS = [{'A': (2, 4)}, {'B': (6, 10)}, {'deg': 90}]


def solve(A=(4, 6), B=(8, 10), deg=60):
    r = Fraction(A[1] ** 2 - A[0] ** 2, B[1] ** 2 - B[0] ** 2)
    return (r.numerator, r.denominator)


def check(A=(4, 6), B=(8, 10), deg=60):
    import math

    def area(r1, r2):
        n = 20000
        dr = (r2 - r1) / n
        return sum(math.radians(deg) * (r1 + (i + 0.5) * dr) * dr for i in range(n))

    r = Fraction(area(*A) / area(*B)).limit_denominator(1000)
    return (r.numerator, r.denominator)
