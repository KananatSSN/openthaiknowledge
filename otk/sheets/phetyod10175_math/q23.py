"""ข้อ 23 — y² = (x + 1) + 1577/(x + 1) − 2 with 1577 = 19 · 83: x + 1 = 19 or 83, y = 10; the sum is 120.

``check`` tries every x that can work."""
from math import isqrt

PARAMS = {'n': 1576}
ANSWER = 120
VARIANTS = [{'n': 23}]


def solve(n=1576):
    total = 0
    for p in range(2, n + 2):
        if (n + 1) % p == 0:
            s = p + (n + 1) // p - 2
            if isqrt(s) ** 2 == s:
                total += p - 1 + isqrt(s)
    return total


def check(n=1576):
    hits = [(x, y) for x in range(1, n + 2) for y in range(1, isqrt(x + n + 1) + 2) if y * y * (x + 1) == n + x * x]
    assert len(hits) == 2
    return sum(map(sum, hits))
