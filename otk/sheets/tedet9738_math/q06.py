"""ข้อ 6 — The least common multiple of 6 and 8.

``check`` rolls the hexagon; n is the number of its sides."""
from math import lcm

PARAMS = {'n': 6}
ANSWER = 24
VARIANTS = [{'n': 5}]


def solve(n=6):
    return lcm(n, 8)


def check(n=6):
    a = b = turns = 0
    while turns == 0 or a or b:
        a, b, turns = (a + 1) % n, (b + 1) % 8, turns + 1
    return turns

