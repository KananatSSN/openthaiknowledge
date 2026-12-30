"""ข้อ 47 — p² − 20q = n² makes p, n odd and q even, so q = 2 and (p − n)(p + n) = 40: p = 7 or 11.

``check`` searches primes; k is the coefficient of x²."""
from math import isqrt

PARAMS = {'k': 5}
ANSWER = ((7, 2), (11, 2))
VARIANTS = [{'k': 3}]


def solve(k=5):
    # rational roots of kx² − px + q with k, q prime: {1, q/k} or {1/k, q}, so p = k + q or 1 + kq
    def prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
    # p > 2 is odd, so q = 2 (k odd)
    return tuple(sorted((p, 2) for p in {k + 2, 1 + 2 * k} if prime(p)))


def check(k=5):
    top = 400
    primes = [n for n in range(2, top) if all(n % d for d in range(2, isqrt(n) + 1))]
    return tuple((p, q) for p in primes for q in primes if p * p >= 4 * k * q and isqrt(p * p - 4 * k * q) ** 2 == p * p - 4 * k * q)
