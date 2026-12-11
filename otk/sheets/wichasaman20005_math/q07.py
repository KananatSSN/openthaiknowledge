"""ข้อ 7 — mean 70/7 = 10; squared deviations 64 + 25 + 4 + 0 + 4 + 25 + 64 = 186, and a sample divides by n − 1 = 6:
s² = 31.

``check`` uses the computing formula (Σx² − (Σx)²/n)/(n − 1) in exact fractions."""
from fractions import Fraction

PARAMS = {'data': (2, 5, 8, 10, 12, 15, 18)}
ANSWER = 31
VARIANTS = [{'data': (1, 2, 3, 4, 5)}, {'data': (4, 4, 7, 9, 11)}, {'data': (10, 20, 30)}]


def solve(data=(2, 5, 8, 10, 12, 15, 18)):
    n = len(data)
    mean = Fraction(sum(data), n)
    return sum((x - mean) ** 2 for x in data) / (n - 1)


def check(data=(2, 5, 8, 10, 12, 15, 18)):
    n = len(data)
    return (Fraction(sum(x * x for x in data)) - Fraction(sum(data) ** 2, n)) / (n - 1)
