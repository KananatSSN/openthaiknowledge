"""ข้อ 23 — Seat the Thais in 5! ways; two Japanese go beside พรประภา and the third into one of 4 other gaps: 120 · 4 · 3!/8! = 1/14.

``check`` lists the seats of the Japanese students round พรประภา; t is the number of Thai students."""
from itertools import combinations
from math import factorial

PARAMS = {'t': 6}
ANSWER = 1 / 14
VARIANTS = [{'t': 5}]


def solve(t=6):
    return factorial(t - 1) * (t - 2) * factorial(3) / factorial(t + 2)


def check(t=6):
    # พรประภา sits in seat 0 of t + 3
    n = t + 3
    ways = list(combinations(range(1, n), 3))
    good = [w for w in ways if 1 in w and n - 1 in w and all((x + 1) % n not in w for x in w)]
    return len(good) / len(ways)
