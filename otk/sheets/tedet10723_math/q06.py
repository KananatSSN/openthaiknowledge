"""ข้อ 6 — x = 4 or −1, and −1 solves the second equation.

``check`` tries the integers; c is the 4."""
from math import isqrt

PARAMS = {'c': 4}
ANSWER = 4
VARIANTS = [{'c': 10}]


def solve(c=4):
    return (3 + isqrt(9 + 4 * c)) // 2


def check(c=4):
    ok = [x for x in range(-60, 61) if x * x - 3 * x - c == 0 and x * x - x - 2 != 0 and x > -2]
    return ok[0] if len(ok) == 1 else None

