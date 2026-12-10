"""ข้อ 2 — highlighting every 12th of 1…2024 round a circle, from 1, visits 2024/gcd(2024, 12) = 506 numbers; 1518 are never highlighted.

The answer is the count. ``check`` walks round the circle until a number repeats.
"""

from math import gcd

PARAMS = {"n": 2024, "k": 12}
ANSWER = 1518
VARIANTS = [{"k": 7}, {"n": 100, "k": 15}, {"n": 360, "k": 24}]


def solve(n=2024, k=12):
    return n - n // gcd(n, k)


def check(n=2024, k=12):
    seen, x = set(), 0
    while x not in seen:
        seen.add(x)
        x = (x + k) % n
    return n - len(seen)
