"""ข้อ 22 — 10 multiples of 5 and 2 of 25.

``check`` multiplies and counts the zeros; n is the 50."""
from math import prod

PARAMS = {'n': 50}
ANSWER = 12
VARIANTS = [{'n': 60}]


def solve(n=50):
    return n // 5 + n // 25


def check(n=50):
    p = str(prod(range(1, n + 1)))
    return len(p) - len(p.rstrip('0'))

