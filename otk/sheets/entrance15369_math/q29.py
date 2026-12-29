"""ข้อ 29 — {3, 4, 5} in the middle, {2, 6} on one side and {1, 7} on the other: 3! · 2! · 2! · 2.

``check`` goes through all the numbers."""
from itertools import permutations

PARAMS = {'digits': (1, 2, 3, 4, 5, 6, 7)}
ANSWER = 48
VARIANTS = [{'digits': (1, 2, 3, 4, 5)}]


def solve(digits=(1, 2, 3, 4, 5, 6, 7)):
    side = (len(digits) - 3) // 2
    ways = 6 * 2
    for k in range(1, side + 1):
        ways *= k * k
    return ways


def check(digits=(1, 2, 3, 4, 5, 6, 7)):
    side, good = (len(digits) - 3) // 2, 0
    for p in permutations(digits):
        left, mid, right = p[:side], p[side:side + 3], p[side + 3:]
        if set(mid) == {3, 4, 5}:
            good += {x % 2 for x in left} != {x % 2 for x in right} and len({x % 2 for x in left}) == len({x % 2 for x in right}) == 1
    return good
