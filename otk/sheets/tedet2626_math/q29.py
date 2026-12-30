"""ข้อ 29 — 3 and 10 have no common factor, so every point is visited.

``check`` moves the robot; s is the step 3."""
from math import gcd

PARAMS = {'s': 3}
ANSWER = 10
VARIANTS = [{'s': 4}]


def solve(s=3):
    return 10 // gcd(10, s)


def check(s=3):
    at, lines = 1, set()
    while True:
        to = (at + s) % 10
        lines.add(frozenset((at, to)))
        at = to
        if at == 1:
            return len(lines)

