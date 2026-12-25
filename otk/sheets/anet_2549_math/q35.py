"""ข้อ 35 — x = 180k and 180k leaves 4k when divided by 11; 4k leaves 7 first for k = 10: 1800.

7 is ``rest``. ``check`` counts up."""
from math import lcm

PARAMS = {'rest': 7}
ANSWER = 1800
VARIANTS = [{'rest': 4}, {'rest': 1}, {'rest': 10}]


def solve(rest):
    step = lcm(9, 12, 15)
    return step * (rest * pow(step, -1, 11) % 11)


def check(rest):
    return next(x for x in range(1, 5000) if x % 9 == x % 12 == x % 15 == 0 and x % 11 == rest)
