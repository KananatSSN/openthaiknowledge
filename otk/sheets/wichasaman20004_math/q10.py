"""ข้อ 10 — class marks 4.5, 14.5, 24.5, 34.5 with 10, 60, 20, 10 people: (45 + 870 + 490 + 345)/100 = 17.5.

The answer is the grouped mean. ``check`` uses the class boundaries' midpoints."""

from fractions import Fraction

PARAMS = {'freq': (10, 60, 20, 10), 'width': 10}
ANSWER = Fraction(35, 2)
VARIANTS = [{'freq': (25, 25, 25, 25)}, {'freq': (1, 2, 3, 4, 5)}, {'width': 5}]


def solve(freq=(10, 60, 20, 10), width=10):
    return Fraction(sum(f * (width * i + Fraction(width - 1, 2)) for i, f in enumerate(freq)), sum(freq))


def check(freq=(10, 60, 20, 10), width=10):
    total = Fraction(0)
    for i, f in enumerate(freq):
        lo, hi = Fraction(-1, 2) + width * i, Fraction(-1, 2) + width * (i + 1)
        total += f * (lo + hi) / 2
    return total / sum(freq)
