"""ข้อ 89 — The second set is −2 times the first: range, deviations double, the coefficient changes sign. Option 2 is wrong.

``check`` computes the measures; k is the multiplier."""
from statistics import mean, pstdev

PARAMS = {'k': -2}
ANSWER = '2'
VARIANTS = [{'k': 0.5}]


def solve(k=-2):
    bigger = abs(k) > 1
    good = (bigger, not bigger, bigger, k < 0)
    return ', '.join(n for n, ok in zip('1234', good) if not ok)


def check(k=-2):
    one = [1, 4, 5, 8, 11, 13]
    two = [k * x for x in one]

    def md(d):
        return sum(abs(x - mean(d)) for x in d) / len(d)
    good = (max(two) - min(two) > max(one) - min(one), pstdev(one) > pstdev(two), md(two) > md(one),
            md(one) / mean(one) > md(two) / mean(two) + 1e-12)
    return ', '.join(n for n, ok in zip('1234', good) if not ok)
