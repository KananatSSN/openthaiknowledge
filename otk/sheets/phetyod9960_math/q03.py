"""ข้อ 3 — 14 = 42 − 28, so m = −1, n = 1 (the smallest solution) and m + n = 0.

``check`` searches for the solution with the smallest |m| + |n|."""
from math import gcd

PARAMS = {'a': 28, 'b': 42}
ANSWER = 0
VARIANTS = [{'a': 30, 'b': 42}]


def solve(a=28, b=42):
    r0, r1, m0, m1, n0, n1 = a, b, 1, 0, 0, 1
    while r1:
        q = r0 // r1
        r0, r1, m0, m1, n0, n1 = r1, r0 - q * r1, m1, m0 - q * m1, n1, n0 - q * n1
    return m0 + n0


def check(a=28, b=42):
    best = min(((abs(m) + abs(n), m + n) for m in range(-50, 51) for n in range(-50, 51)
                if a * m + b * n == gcd(a, b)))
    return best[1]
