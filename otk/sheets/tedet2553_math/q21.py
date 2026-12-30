"""ข้อ 21 — The periods 4, 3 and 8 s meet every 24 s.

``check`` looks at every second of the ten minutes; m is the 10 minutes."""
from math import lcm

PARAMS = {'m': 10}
ANSWER = 25
VARIANTS = [{'m': 6}]


def solve(m=10):
    return 60 * m // lcm(4, 3, 8)


def check(m=10):
    return sum(15 * t % 60 == 0 and 20 * t % 60 == 0 and t % 8 == 0 for t in range(1, 60 * m + 1))

