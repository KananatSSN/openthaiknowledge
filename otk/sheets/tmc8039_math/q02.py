"""ข้อ 2 — a = ab − b², so a(b − 1) = b² and a = b²/(b − 1).

``check`` solves the equation for a number b by halving; b is that number."""
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = Fraction(9, 2)
VARIANTS = [{'b': 5}]


def solve(b=3):
    return Fraction(b * b, b - 1)


def check(b=3):
    lo, hi = Fraction(0), Fraction(100)
    for _ in range(60):                                     # a − b − a/b grows with a for b > 1
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a - b - a / b < 0 else (lo, a)
    return lo.limit_denominator(1000)

