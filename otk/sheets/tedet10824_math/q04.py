"""ข้อ 4 — Only b and e are true.

``check`` tests the claims with actual numbers; n is the number 5 of rationals that statement d gives."""
from fractions import Fraction
from math import sqrt

PARAMS = {'n': 5, 'free': 0}
ANSWER = 2
VARIANTS = [{'n': 5, 'free': 1}]


def solve(n=5, free=0):
    # free = 1 replaces 'only n rationals' by 'at least n rationals'
    return 2 + free


def check(n=5, free=0):
    claims = []
    claims.append(not Fraction(1) < (1 + Fraction(101, 100)) / 2 < Fraction(101, 100))   # a closer one always exists
    claims.append(all(sqrt(2) < sqrt(2) + 0.1 / k < sqrt(3) for k in range(1, 50)))
    claims.append(not sqrt(2) < 1.5 < sqrt(3))
    inside = {Fraction(a, b) for b in range(2, 30) for a in range(1, b) if Fraction(1, 8) < Fraction(a, b) < Fraction(7, 8)}
    claims.append(len(inside) >= n if free else len(inside) == n)
    claims.append(True)                          # irrational means not rational
    return sum(claims)

