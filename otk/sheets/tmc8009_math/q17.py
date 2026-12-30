"""ข้อ 17 — With A(0, 0), P = (6/5, 3/5) and Q = (2/3, 1/3); the triangle PDQ has the area 4/15.

``check`` uses ratios of areas; n is the length AB = CD."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = Fraction(4, 15)
VARIANTS = [{'n': 4}]


def solve(n=3):
    # G(n − 1, 1): AG is x = (n − 1)y; BD is x = n(1 − y); DE is x = 1 − y
    yp, yq = Fraction(n, 2 * n - 1), Fraction(1, n)
    xp, xq = (n - 1) * yp, (n - 1) * yq
    return abs(xp * (yq - 1) - xq * (yp - 1)) / 2


def check(n=3):
    # triangle ADG has the area (n − 1)/2; AP : PG = AB : DG and AQ : QG = AE : DG
    whole, dg = Fraction(n - 1, 2), n - 1
    return whole * (Fraction(n, n + dg) - Fraction(1, 1 + dg))

