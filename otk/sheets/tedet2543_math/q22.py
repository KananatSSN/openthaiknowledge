"""ข้อ 22 — 2, 3 and 5 fail; 7 gives 23, 43, 53, 73, 83 and 103.

``check`` tests with a sieve; a is the second number added."""
from math import isqrt

PARAMS = {'a': 36}
ANSWER = 7
VARIANTS = [{'a': 126}]


def solve(a=36):
    prime = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
    return next(p for p in range(2, 10000) if prime(p) and all(prime(p + k) for k in (16, a, 46, 66, 76, 96)))


def check(a=36):
    limit = 20000
    sieve = bytearray([1]) * limit
    sieve[0] = sieve[1] = 0
    for i in range(2, 142):
        if sieve[i]:
            sieve[i * i::i] = bytes(len(range(i * i, limit, i)))
    p = 2
    while not (sieve[p] and all(sieve[p + k] for k in (16, a, 46, 66, 76, 96))):
        p += 1
    return p

