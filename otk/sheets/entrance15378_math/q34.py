"""ข้อ 34 — six years add 6 to the mean, 5, and leave the variance, 10, alone.

``check`` measures the older ages."""
from math import sqrt

PARAMS = {'ages': (1, 3, 4, 7, 10), 'years': 6}
ANSWER = 0.28747978728803447
VARIANTS = [{'years': 4}, {'years': 0}]


def solve(ages=(1, 3, 4, 7, 10), years=6):
    n, m = len(ages), sum(ages) / len(ages)
    return sqrt(sum(a * a for a in ages) / n - m * m) / (m + years)


def check(ages=(1, 3, 4, 7, 10), years=6):
    later = [a + years for a in ages]
    m = sum(later) / len(later)
    return sqrt(sum((a - m) ** 2 for a in later) / len(later)) / m
