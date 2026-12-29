"""ข้อ 17 — Fruit is 20%, which is 15 + 12 + 10 + 23 = 60 people, so there are 300 in all.

``check`` tries totals."""
from fractions import Fraction

PARAMS = {'percent': (30, 50), 'fruit': (15, 12, 10, 23)}
ANSWER = 300
VARIANTS = [{'percent': (40, 45)}, {'fruit': (20, 10, 5, 15)}, {'percent': (25, 50), 'fruit': (8, 12, 14, 16)}]


def solve(percent=(30, 50), fruit=(15, 12, 10, 23)):
    return Fraction(100 * sum(fruit), 100 - sum(percent))


def check(percent=(30, 50), fruit=(15, 12, 10, 23)):
    for n in range(1, 5000):
        if sum(Fraction(p * n, 100) for p in percent) + sum(fruit) == n:
            return n
