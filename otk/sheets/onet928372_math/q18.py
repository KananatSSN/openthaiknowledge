"""ข้อ 18 — lcm(4, 9, 12) = 36.

``check`` goes second by second; c is the 12."""
from math import lcm

PARAMS = {'c': 12}
ANSWER = 36
VARIANTS = [{'c': 10}]


def solve(c=12):
    return lcm(4, 9, c)


def check(c=12):
    t = 1
    while t % 4 or t % 9 or t % c:
        t += 1
    return t

