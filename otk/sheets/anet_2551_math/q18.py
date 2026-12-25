"""ข้อ 18 — 3·(1/5)²·(4/5) = 12/125.

``bad``, ``total``, ``times`` and ``k`` are the 2, 10, 3 and 2. ``check`` lists the draws."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'bad': 2, 'total': 10, 'times': 3, 'k': 2}
ANSWER = Fraction(12, 125)
VARIANTS = [{'k': 0}, {'bad': 5, 'k': 1}, {'bad': 1, 'total': 6, 'times': 4}]


def solve(bad, total, times, k):
    p = Fraction(bad, total)
    return comb(times, k) * p ** k * (1 - p) ** (times - k)


def check(bad, total, times, k):
    draws = product(range(total), repeat=times)
    return Fraction(sum(sum(b < bad for b in d) == k for d in draws), total ** times)
