"""ข้อ 17 — 0 is used and five of the six digits 2, 3, 5, 6, 8, 9 join it: 6 choices and 6! orders, 6 × 6! = 4,320.

``check`` lists the codes."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'banned': 3, 'length': 6}
ANSWER = 4320
VARIANTS = [{'banned': 2}, {'length': 4}, {'banned': 4, 'length': 5}]


def solve(banned=3, length=6):
    return comb(9 - banned, length - 1) * factorial(length)


def check(banned=3, length=6):
    digits = [0] + [d for d in (2, 3, 5, 6, 8, 9, 7, 4, 1)][:9 - banned]
    return sum(0 in code for code in permutations(digits, length))
