"""ข้อ 22 — the classes are 21–25, 26–30, …, 46–50 with 9, 8, 7, 13, 6, 7 people and midpoints 23, 28, …, 48: 1750/50 = 35.

``upto`` are the running totals. ``check`` spreads each class evenly over its five ages."""
from fractions import Fraction

PARAMS = {'upto': (9, 17, 24, 37, 43, 50)}
ANSWER = 35
VARIANTS = [{'upto': (10, 20, 30, 40, 50, 60)}, {'upto': (5, 6, 20, 30, 35, 40)}, {'upto': (1, 3, 6, 10, 15, 21)}]


def solve(upto):
    # the mean is the top midpoint less 5 for every class a person is below the last
    return 48 - Fraction(5 * sum(upto[:-1]), upto[-1])


def check(upto):
    ages, before = [], 0
    for i, u in enumerate(upto):
        for age in range(21 + 5 * i, 26 + 5 * i):
            ages += [age] * (u - before)
        before = u
    return Fraction(sum(ages), len(ages))
