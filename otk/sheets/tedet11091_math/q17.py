"""ข้อ 17 — 30, 60 and 90.

``check`` says all numbers; m is the 15."""
from math import lcm

PARAMS = {'m': 15}
ANSWER = 180
VARIANTS = [{'m': 14}]


def solve(m=15):
    step = lcm(6, m)
    return sum(range(step, 101, step))


def check(m=15):
    return sum(n for n in range(1, 101) if n % 6 == 0 and n % m == 0)

