"""ข้อ 34 — 3 adults can drive and the other 6 people sit in the 6 other seats in 6! ways: 3 · 720 = 2,160.

``check`` lists the seatings."""
from itertools import permutations
from math import factorial

PARAMS = {'adults': 3, 'children': 4}
ANSWER = 2160
VARIANTS = [{'adults': 2}, {'children': 3}]


def solve(adults=3, children=4):
    return adults * factorial(adults + children - 1)


def check(adults=3, children=4):
    return sum(p[0] < adults for p in permutations(range(adults + children)))
