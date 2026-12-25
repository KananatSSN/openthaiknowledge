"""ข้อ 27 — 403 = 13·31 and 465 = 15·31 give a = 31; 431 is prime, so b = 1 and a − b = 30.

``p``, ``q`` and ``m`` are the 403, 431 and 465. ``check`` tries every divisor."""
from math import gcd

PARAMS = {'p': 403, 'q': 431, 'm': 465}
ANSWER = 30
VARIANTS = [{'q': 155}, {'p': 93, 'q': 62}, {'p': 48, 'q': 90, 'm': 120}]


def solve(p, q, m):
    return gcd(p, m) - gcd(q, m)


def check(p, q, m):
    best = lambda a: max(d for d in range(1, m + 1) if a % d == 0 and m % d == 0)
    return best(p) - best(q)
