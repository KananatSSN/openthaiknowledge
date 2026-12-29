"""ข้อ 30 — (24 + 40 + 96 + 140)/50 = 6 books.

``check`` lists the students."""
import statistics
from fractions import Fraction

PARAMS = {'books': (4, 5, 6, 7), 'people': (6, 8, 16, 20)}
ANSWER = 6
VARIANTS = [{'people': (10, 20, 10, 10)}, {'books': (1, 2, 3, 4)}, {'people': (5, 5, 5, 25)}]


def solve(books=(4, 5, 6, 7), people=(6, 8, 16, 20)):
    return Fraction(sum(b * p for b, p in zip(books, people)), sum(people))


def check(books=(4, 5, 6, 7), people=(6, 8, 16, 20)):
    return statistics.mean([Fraction(b) for b, p in zip(books, people) for _ in range(p)])
