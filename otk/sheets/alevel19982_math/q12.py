"""ข้อ 12 — Two years at 2% and then two half-years at 1.5%: 200,000(1.02)²(1.015)² baht.

``check`` adds the interest period by period."""
from fractions import Fraction

PARAMS = {'loan': 200000, 'first': 2, 'second': 3}
ANSWER = 200000 * 1.02 ** 2 * 1.015 ** 2
VARIANTS = [{'loan': 50000}, {'first': 4}, {'second': 5}]


def solve(loan=200000, first=2, second=3):
    return loan * (1 + first / 100) ** 2 * (1 + second / 200) ** 2


def check(loan=200000, first=2, second=3):
    owed = Fraction(loan)
    for rate in (Fraction(first), Fraction(first), Fraction(second, 2), Fraction(second, 2)):
        owed += owed * rate / 100
    return owed
