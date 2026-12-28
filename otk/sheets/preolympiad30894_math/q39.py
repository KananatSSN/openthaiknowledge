"""ข้อ 39 — One part is 5,000 baht and the difference is 2 parts: 10,000 baht.

``check`` works out A's salary first."""
from fractions import Fraction

PARAMS = {'a': 5, 'b': 7, 'salary': 35_000}
ANSWER = 10_000
VARIANTS = [{'a': 4}, {'salary': 21_000}, {'a': 3, 'b': 8, 'salary': 24_000}]


def solve(a=5, b=7, salary=35_000):
    return Fraction(salary * (b - a), b)


def check(a=5, b=7, salary=35_000):
    first = next(s for s in range(0, salary, 1000) if s * b == a * salary)
    return salary - first
