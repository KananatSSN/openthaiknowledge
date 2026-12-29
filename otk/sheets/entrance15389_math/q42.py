"""ข้อ 42 — 34 multiples of 3, 21 of 5, less 7 of 15.

``check`` tests every number."""
from math import gcd

PARAMS = {'top': 100}
ANSWER = 48
VARIANTS = [{'top': 60}, {'top': 200}]


def solve(top=100):
    return top // 3 + top // 5 - top // 15 + 1


def check(top=100):
    return sum(gcd(n, 15) != 1 for n in range(top + 1))
