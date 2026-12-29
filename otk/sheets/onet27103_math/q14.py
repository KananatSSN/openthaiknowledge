"""ข้อ 14 — (20 + 34 + 24 + 12 + 10)/50 = 2 days.

``check`` lists the staff."""
import statistics
from fractions import Fraction

PARAMS = {'people': (20, 17, 8, 3, 2)}
ANSWER = 2
VARIANTS = [{'people': (10, 10, 10, 10, 10)}, {'people': (5, 10, 5, 20, 10)}, {'people': (30, 5, 5, 5, 5)}]


def solve(people=(20, 17, 8, 3, 2)):
    return Fraction(sum(d * n for d, n in enumerate(people, 1)), sum(people))


def check(people=(20, 17, 8, 3, 2)):
    return statistics.mean([Fraction(d) for d, n in enumerate(people, 1) for _ in range(n)])
