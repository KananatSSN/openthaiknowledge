"""ข้อ 26 — (t − 7)(t + 5) is a prime number only for t = 8: x = 0, …, 4.

``check`` tests the pairs; c is the 35."""
from math import isqrt

PARAMS = {'c': 35}
ANSWER = 5
VARIANTS = [{'c': 8}]


def solve(c=35):
    t = 1 + isqrt(1 + c) + 1
    return t // 2 + 1


def check(c=35):
    def prime(v):
        return v > 1 and all(v % d for d in range(2, isqrt(v) + 1))
    return sum(prime((2 * x + y) ** 2 - 2 * (2 * x + y) - c) for x in range(40) for y in range(80))

