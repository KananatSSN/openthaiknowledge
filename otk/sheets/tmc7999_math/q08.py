"""ข้อ 8 — Q(n)Q(n + 1) is a square exactly when n is not prime. Of 599, 699, 799, 899, 999 only 599 is prime.

``check`` multiplies the primes and takes whole square roots; first is the 599."""
from math import isqrt

PARAMS = {'first': 599}
ANSWER = (599,)
VARIANTS = [{'first': 199}]


def solve(first=599):
    return tuple(n for n in range(first, first + 500, 100) if all(n % d for d in range(2, isqrt(n) + 1)))


def check(first=599):
    def Q(n):
        out = 1
        for p in range(2, n):
            if all(p % d for d in range(2, p)):
                out *= p
        return out
    values = {n: Q(n) * Q(n + 1) for n in range(first, first + 500, 100)}
    return tuple(n for n, v in values.items() if isqrt(v) ** 2 != v)

