"""ข้อ 16 — 4!·4! of the 8! arrangements fit: 1/70.

``check`` looks only at which cakes stand on the top shelf."""
from fractions import Fraction
from itertools import combinations
from math import factorial

PARAMS = {'fruit': 4, 'other': 4}
ANSWER = Fraction(1, 70)
VARIANTS = [{'fruit': 3}, {'other': 5}, {'fruit': 2, 'other': 6}]


def solve(fruit=4, other=4):
    return Fraction(factorial(fruit) * factorial(other), factorial(fruit + other))


def check(fruit=4, other=4):
    tops = list(combinations(range(fruit + other), fruit))          # the top shelf holds as many as there are fruit cakes
    return Fraction(sum(max(t) < fruit for t in tops), len(tops))
