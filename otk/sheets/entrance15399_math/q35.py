"""ข้อ 35 — Seat the husband; his wife takes one of 2 places, the other men 5! and the other women 5! orders.

``check`` lists the seatings with the husband fixed."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 6}
ANSWER = 28800
VARIANTS = [{'n': 4}]


def solve(n=6):
    return 2 * factorial(n - 1) ** 2


def check(n=6):
    count = 0
    for women in permutations(range(n)):        # the seats 1, 3, 5, … ; woman 0 is the wife, the husband is in seat 0
        if (2 * women.index(0) + 1) % (2 * n) in (1, 2 * n - 1):
            count += sum(1 for _ in permutations(range(n - 1)))
    return count
