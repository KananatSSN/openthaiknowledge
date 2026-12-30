"""ข้อ 7 — 19900191 and 19900197 are divisible by 3, 19900195 by 5 and 19900199 by 11, so x = 3.

``check`` divides by all numbers up to the square root; n is made of the first seven digits."""
from math import isqrt

PARAMS = {'n': 1990019}
ANSWER = (3,)
VARIANTS = [{'n': 1990020}]


def solve(n=1990019):
    top = isqrt(10 * n + 9)
    sieve = [True] * (top + 1)
    primes = []
    for p in range(2, top + 1):
        if sieve[p]:
            primes.append(p)
            for q in range(p * p, top + 1, p):
                sieve[q] = False
    return tuple(x for x in (1, 3, 5, 7, 9) if all((10 * n + x) % p for p in primes))


def check(n=1990019):
    return tuple(x for x in (1, 3, 5, 7, 9) if all((10 * n + x) % d for d in range(2, isqrt(10 * n + x) + 1)))
