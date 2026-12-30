"""ข้อ 8 — Q(a)Q(b) is a square only when no prime p has a ≤ p < b. The primes are 499 and 503, so the second, fourth and fifth values
are whole numbers (Q(509) does not contain 509): 3. The printed key gives 2.

``check`` multiplies the primes and takes whole square roots; first is the 499."""
from math import isqrt

PARAMS = {'first': 499}
ANSWER = 3
VARIANTS = [{'first': 99}]


def solve(first=499):
    def prime(v):
        return all(v % d for d in range(2, isqrt(v) + 1))
    return sum(not any(prime(p) for p in range(a, a + 2)) for a in range(first, first + 10, 2))


def check(first=499):
    def Q(n):
        out = 1
        for p in range(2, n):
            if all(p % d for d in range(2, p)):
                out *= p
        return out
    values = [Q(first + 2 * k) * Q(first + 2 * k + 2) for k in range(5)]
    return sum(isqrt(v) ** 2 == v for v in values)
