"""ข้อ 19 — gcd(42, 63) = 21.

``check`` cuts off the largest squares; b is the 63."""
from math import gcd

PARAMS = {'b': 63}
ANSWER = 21
VARIANTS = [{'b': 70}]


def solve(b=63):
    return gcd(42, b)


def check(b=63):
    a = 42
    while a != b:
        a, b = min(a, b), abs(a - b)
    return a

