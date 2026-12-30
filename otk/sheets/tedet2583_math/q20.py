"""ข้อ 20 — ABP is 1/5 of the square and PMCN too.

``check`` uses coordinates; s is the 12."""
from fractions import Fraction

PARAMS = {'s': 12}
ANSWER = 30
VARIANTS = [{'s': 16}]


def solve(s=12):
    return Fraction(5 * s, 2)


def check(s=12):
    # A = (0, 10), B = (0, 0), C = (10, 0), M = (5, 0), N = (10, 5)
    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    x = next(Fraction(i, 10) for i in range(101) if Fraction(i, 20) == 10 - Fraction(i, 5))
    P = (x, x / 2)
    part = area((0, 10), (0, 0), P) + area(P, (5, 0), (10, 0), (10, 5))
    return s * 100 / part

