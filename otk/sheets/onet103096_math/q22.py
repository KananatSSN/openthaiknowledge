"""ข้อ 22 — 310/40 = 7.75 years, which is 7 years 9 months.

The answer is (years, months). ``check`` works in months."""
from fractions import Fraction

PARAMS = {'ages': (6, 7, 8, 9), 'people': (5, 10, 15, 10)}
ANSWER = (7, 9)
VARIANTS = [{'people': (10, 15, 10, 5)}, {'people': (10, 10, 10, 10)}, {'ages': (10, 11, 12, 13)}]


def solve(ages=(6, 7, 8, 9), people=(5, 10, 15, 10)):
    mean = Fraction(sum(a * p for a, p in zip(ages, people)), sum(people))
    return (mean // 1, mean % 1 * 12)


def check(ages=(6, 7, 8, 9), people=(5, 10, 15, 10)):
    months = [12 * a for a, p in zip(ages, people) for _ in range(p)]
    return divmod(Fraction(sum(months), len(months)), 12)
