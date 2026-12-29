"""ข้อ 1 — 100 has the primes 2 and 5, and 1000 · (1/2) · (4/5) numbers avoid both.

``check`` counts them with a greatest common divisor."""
from math import gcd

PARAMS = {'top': 1000, 'n': 100}
ANSWER = 400
VARIANTS = [{'top': 600}, {'n': 60, 'top': 900}]


def solve(top=1000, n=100):
    out = top
    for p in (2, 3, 5, 7):
        if n % p == 0:
            out = out * (p - 1) // p
    return out


def check(top=1000, n=100):
    return sum(gcd(k, n) == 1 for k in range(1, top + 1))
