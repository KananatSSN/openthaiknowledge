"""ข้อ 8 — the odd multiples of 5 up to 400.

``check`` takes every g.c.d."""
from math import gcd

PARAMS = {'top': 400}
ANSWER = 40
VARIANTS = [{'top': 200}, {'top': 333}]


def solve(top=400):
    return (top // 5 + 1) // 2


def check(top=400):
    return sum(gcd(x, 40) == 5 for x in range(1, top + 1))
