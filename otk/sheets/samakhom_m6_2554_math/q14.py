"""ข้อ 14 — the squares of the standard marks add to the number of people, 42: 1,050,000/42 = 25,000 baht.

``n`` is the 42. ``check`` tries groups of different sizes."""
from fractions import Fraction

PARAMS = {'n': 42}
ANSWER = 25000
VARIANTS = [{'n': 21}, {'n': 50}, {'n': 7}]


def solve(n):
    return Fraction(1050000, n)


def check(n):
    for size in range(2, 200):
        data = range(size)
        m = Fraction(sum(data), size)
        var = sum((x - m) ** 2 for x in data) / size
        if sum((x - m) ** 2 / var for x in data) == n:
            return Fraction(1000000, size) * Fraction(105, 100)
    return None
