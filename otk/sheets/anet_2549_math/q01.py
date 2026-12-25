"""ข้อ 1 — a already holds a factor 2, so doubling the odd b leaves the least common multiple alone: choice 4.

2 is ``k`` in choices 3 and 4. The answer lists the choices that always hold. ``check`` tries all a and b up to 60."""
from math import gcd, lcm

PARAMS = {'k': 2}
ANSWER = (4,)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]


def solve(k):
    # a = 6, b = 3 and a = 6, b = 9 spoil 1 and 2; a = 2k·…, b = 1 spoils 3 unless k = 1
    return tuple(i for i, r in enumerate((False, False, k == 1, k in (1, 2)), 1) if r)


def check(k):
    pairs = [(a, b) for a in range(2, 61, 2) for b in range(1, 60, 2)]
    prime = lambda n: n > 1 and all(n % d for d in range(2, n))
    rules = (lambda a, b: gcd(a, b) == 1, lambda a, b: prime(a + b), lambda a, b: gcd(a, b) == gcd(a, k * b),
             lambda a, b: lcm(a, b) == lcm(a, k * b))
    return tuple(i for i, r in enumerate(rules, 1) if all(r(a, b) for a, b in pairs))
