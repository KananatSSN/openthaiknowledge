"""ข้อ 8 — the marks were 5 − 3 + 1 = 3 too high in all, and the mean fell by 0.05: 60 students.

``over`` holds the errors and ``new`` the 64.95. ``check`` tries every number of students."""
from fractions import Fraction

PARAMS = {'over': (5, -3, 1), 'new': Fraction(1299, 20)}
ANSWER = 60
VARIANTS = [{'over': (5, 3, 1)}, {'new': Fraction(647, 10)}, {'over': (-2, -2, 0), 'new': Fraction(326, 5)}]


def solve(over, new):
    return Fraction(sum(over)) / (65 - new)


def check(over, new):
    for n in range(3, 1000):
        total = 65 * n
        for e in over:
            total -= e
        if Fraction(total, n) == new:
            return n
    return None
