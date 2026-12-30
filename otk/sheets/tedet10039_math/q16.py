"""ข้อ 16 — The least common multiple of 6 and 9.

``check`` watches both lights second by second; d is the dark time of the second."""
from math import lcm

PARAMS = {'d': 4}
ANSWER = 18
VARIANTS = [{'d': 3}]


def solve(d=4):
    return lcm(4 + 2, 5 + d)


def check(d=4):
    starts = lambda t, on, off: t % (on + off) == 0
    return next(t for t in range(1, 1000) if starts(t, 4, 2) and starts(t, 5, d))

