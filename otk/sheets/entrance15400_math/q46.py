"""ข้อ 46 — 2 drivers, then 5 and 4 people for the other two seats.

``check`` lists the seatings."""
from itertools import permutations

PARAMS = {'drivers': 2}
ANSWER = 40
VARIANTS = [{'drivers': 3}]


def solve(drivers=2):
    return drivers * 5 * 4


def check(drivers=2):
    return sum(p[0] < drivers for p in permutations(range(6), 3))
