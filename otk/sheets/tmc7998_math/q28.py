"""ข้อ 28 — The prime before 499 is 491, so k = 492, …, 498: 7 · 495 = 3465.

``check`` multiplies the primes for every k; n is the 499."""
from math import isqrt, prod

PARAMS = {'n': 499}
ANSWER = 3465
VARIANTS = [{'n': 211}]


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def solve(n=499):
    k, total = n - 1, 0
    while not prime(k):
        total, k = total + k, k - 1
    return total


def check(n=499):
    primes = [p for p in range(n) if prime(p)]
    whole = prod(primes)
    return sum(k for k in range(1, n) if prod(p for p in primes if p < k) == whole)

