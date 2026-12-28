"""ข้อ 6 — ⅔ − ¼ = 5/12 of Tata's money is 45,000, so Tata has 108,000 baht.

``check`` tries amounts in thousands."""
from fractions import Fraction

PARAMS = {'before': Fraction(2, 3), 'after': Fraction(1, 4), 'paid': 45_000}
ANSWER = 108_000
VARIANTS = [{'paid': 30_000}, {'after': Fraction(1, 6)}, {'before': Fraction(3, 4), 'after': Fraction(1, 2), 'paid': 9000}]


def solve(before=Fraction(2, 3), after=Fraction(1, 4), paid=45_000):
    return paid / (before - after)


def check(before=Fraction(2, 3), after=Fraction(1, 4), paid=45_000):
    return next(t for t in range(1000, 500_000, 1000) if before * t - paid == after * t)
