"""ข้อ 28 — The bags last 77, 28 and 22 days.

``check`` feeds day by day; g is the part of the goat food left in quarters."""
from fractions import Fraction
from math import gcd

PARAMS = {'g': 3}
ANSWER = 308
VARIANTS = [{'g': 2}]


def solve(g=3):
    days = [Fraction(7, 1 - Fraction(*x)) for x in ((10, 11), (g, 4), (15, 22))]
    n = days[0]
    for d in days[1:]:
        n = n * d / gcd(int(n), int(d))
    return n


def check(g=3):
    eat = [(1 - Fraction(*x)) / 7 for x in ((10, 11), (g, 4), (15, 22))]
    left, day = [Fraction(1)] * 3, 0
    while day == 0 or any(left):
        left = [(x if x else 1) - e for x, e in zip(left, eat)]
        day += 1
    return day

