"""ข้อ 8 — 26 = 2 · 13 divides 20!, so the remainder is that of −25: 1.

``check`` computes the number; c is the 25."""
from math import factorial

PARAMS = {'c': 25}
ANSWER = 1
VARIANTS = [{'c': 24}]


def solve(c=25):
    return -c % 26


def check(c=25):
    v = factorial(20) - c
    return v - v // 26 * 26

