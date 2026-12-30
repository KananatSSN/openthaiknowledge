"""ข้อ 23 — Dₙ = n(n − 1)/2, so the sum is 2(1/3 − 1/2012) = 2009/3018 and b − a = 1009.

``check`` adds the fractions; last is the 2012."""
from fractions import Fraction

PARAMS = {'last': 2012}
ANSWER = 1009
VARIANTS = [{'last': 100}]


def solve(last=2012):
    v = Fraction(2 * (last - 3), 3 * last)
    return v.denominator - v.numerator


def check(last=2012):
    total = Fraction(0)
    for n in range(4, last + 1):
        diagonals = n * (n - 3) // 2
        total += Fraction(1, diagonals + n)
    return total.denominator - total.numerator
