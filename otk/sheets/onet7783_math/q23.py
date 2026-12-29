"""ข้อ 23 — On day 10 the cut is 5 + 9 · 3 = 32%: 1,200 · 0.68 = 816 baht.

``check`` goes day by day."""
from fractions import Fraction

PARAMS = {'price': 1200, 'first': 5, 'more': 3, 'day': 10}
ANSWER = 816
VARIANTS = [{'price': 900}, {'day': 6}, {'first': 10, 'more': 4}]


def solve(price=1200, first=5, more=3, day=10):
    return Fraction(price * (100 - first - (day - 1) * more), 100)


def check(price=1200, first=5, more=3, day=10):
    pay = price - Fraction(price * first, 100)
    for _ in range(day - 1):
        pay -= Fraction(price * more, 100)
    return pay
