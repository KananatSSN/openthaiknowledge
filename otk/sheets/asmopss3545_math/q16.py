"""ข้อ 16 — n must leave the remainder 1 − m² on division by 5: 13 of the 64 pairs, and 13 + 64 = 77.

``solve`` counts remainders; ``check`` lists the pairs."""
from math import gcd

PARAMS = {'k': 5}
ANSWER = 77
VARIANTS = [{'k': 3}]


def solve(k=5):
    left = [sum(c % k == r for c in range(1, 9)) for r in range(k)]
    a = sum(left[r] * left[(1 - r * r) % k] for r in range(k))
    g = gcd(a, 64)
    return a // g + 64 // g


def check(k=5):
    a = sum((m * m + n - 1) % k == 0 for m in range(1, 9) for n in range(1, 9))
    b = 64
    while a % 2 == 0 and b % 2 == 0:
        a, b = a // 2, b // 2
    return a + b
