"""ข้อ 26 — The data are 1, 3, 5, 6, 7, 9, 10, 14, 18, 22; the middle ones are 7 and 9: 8.

``check`` counts the values on each side."""
import statistics
from fractions import Fraction

PARAMS = {'n': 10, 'add': 2}
ANSWER = 8
VARIANTS = [{'n': 14}, {'n': 7}, {'n': 6, 'add': -3}]


def solve(n=10, add=2):
    return statistics.median([Fraction(i if i % 2 else 2 * i + add) for i in range(1, n + 1)])


def check(n=10, add=2):
    data = [i for i in range(1, n + 1, 2)] + [2 * i + add for i in range(2, n + 1, 2)]
    middle = [v for v in data if 2 * sum(x < v for x in data) <= n and 2 * sum(x > v for x in data) <= n]
    return Fraction(min(middle) + max(middle), 2)
