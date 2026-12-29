"""ข้อ 24 — P₇₀ of 15 marks is at place 0.7 · 16 = 11.2: 37 + 0.2 · 5 = 38.

``check`` uses the statistics module."""
import statistics
from fractions import Fraction

MARKS = (7, 9, 22, 23, 23, 23, 28, 30, 30, 35, 37, 42, 44, 45, 50)
PARAMS = {'percent': 70}
ANSWER = 38
VARIANTS = [{'percent': 50}, {'percent': 30}, {'percent': 85}]


def solve(percent=70):
    place = Fraction(percent * (len(MARKS) + 1), 100)
    k = int(place)
    return MARKS[k - 1] + (place - k) * (MARKS[k] - MARKS[k - 1])


def check(percent=70):
    return statistics.quantiles([Fraction(m) for m in MARKS], n=100)[percent - 1]
