"""ข้อ 11 — Only B and E are right.

``check`` tests every claim with exact numbers; n is the 7 integers that A states."""
from fractions import Fraction

PARAMS = {'n': 7}
ANSWER = 2
VARIANTS = [{'n': 5}]


def solve(n=7):
    return 2 + (n == 5)


def check(n=7):
    def rational_root(v, p):
        return any(Fraction(a, b) ** p == v for b in range(1, 100) for a in range(0, 3 * b + 1))
    A = len([k for k in range(-9, 10) if -3 < k < 3]) == n
    B = 2 ** 3 == 8 and 8 * 8 == 64
    C = rational_root(Fraction(144, 100), 2) and rational_root(Fraction(1, 900), 3)
    D = any(3 < k * k < 4 for k in range(3))
    E = Fraction(6, 9) ** 2 == Fraction(4, 9)
    return sum((A, B, C, D, E))

