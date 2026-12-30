"""ข้อ 8 — p⁴ + 1 is even for odd p, so p = 2: 35, 67, 131 and 259 = 7 · 37. The primes are p⁶ + 3 and p⁷ + 3.

The answer is the option letter; ``check`` tries the primes below 50; c is the 3."""
from math import isqrt

PARAMS = {'c': 3}
ANSWER = 'B'
VARIANTS = [{'c': 1}, {'c': 5}]


def letter(good):
    return {(5, 6): 'A', (6, 7): 'B', (7, 8): 'C'}.get(good, 'D' if len(good) < 2 else 'E' if len(good) > 2 else 'ไม่มี')


def solve(c=3):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
    return letter(tuple(e for e in (5, 6, 7, 8) if prime(2 ** e + c)))


def check(c=3):
    top = 7000000
    sieve = bytearray([1]) * top
    sieve[0] = sieve[1] = 0
    for p in range(2, isqrt(top) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes(len(range(p * p, top, p)))
    found = {tuple(e for e in (5, 6, 7, 8) if sieve[p ** e + c]) for p in range(2, 50) if sieve[p] and sieve[p ** 4 + 1]}
    assert len(found) == 1
    return letter(found.pop())

