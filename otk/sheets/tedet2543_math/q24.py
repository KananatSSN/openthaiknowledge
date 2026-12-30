"""ข้อ 24 — Each diagonal passes 10 + 8 − 2 = 16 pieces and they share none.

``check`` tests every piece; h is the number of rows 8."""
from math import gcd

PARAMS = {'h': 8}
ANSWER = 48
VARIANTS = [{'h': 6}]


def solve(h=8):
    return 10 * h - 2 * (10 + h - gcd(10, h))


def check(h=8):
    n = 0
    for x in range(10):
        for y in range(h):
            # a diagonal passes the inside if corners lie on both sides
            up = [(h * (x + a) - 10 * (y + b)) for a in (0, 1) for b in (0, 1)]
            down = [(h * (10 - x - a) - 10 * (y + b)) for a in (0, 1) for b in (0, 1)]
            n += not (min(up) < 0 < max(up)) and not (min(down) < 0 < max(down))
    return n

