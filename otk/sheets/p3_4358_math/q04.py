"""ข้อ 4 — 499.25 baht is the least (option 3).

The answer is the 1-based option with the least amount. ``check`` compares in satang."""

from fractions import Fraction

PARAMS = {'opts': [500.25, 500.5, 499.25, 499.75]}
ANSWER = 3
VARIANTS = [{'opts': [500.25, 500.5, 499.75, 499.25]}, {'opts': [98.5, 100.0, 99.0, 98.75]}, {'opts': [10.05, 10.5, 10.25, 10.75]}]


def solve(opts=[500.25, 500.5, 499.25, 499.75]):
    v = [Fraction(str(x)) for x in opts]
    return v.index(min(v)) + 1


def check(opts=[500.25, 500.5, 499.25, 499.75]):
    s = [round(x * 100) for x in opts]
    for i, x in enumerate(s):
        if all(x < y for j, y in enumerate(s) if j != i):
            return i + 1
    return None
