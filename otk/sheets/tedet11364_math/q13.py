"""ข้อ 13 — The edge is 72 and there are 4 · 18 · 3 boxes.

``check`` tries the edges; h is the height 24 cm."""
from math import lcm

PARAMS = {'h': 24}
ANSWER = 288
VARIANTS = [{'h': 27}]


def solve(h=24):
    A = lcm(18, 4, h)
    return A + (A // 18) * (A // 4) * (A // h)


def check(h=24):
    A = 1
    while A % 18 or A % 4 or A % h:
        A += 1
    return A + A ** 3 // (18 * 4 * h)

