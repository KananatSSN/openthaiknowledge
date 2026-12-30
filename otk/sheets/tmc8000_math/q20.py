"""ข้อ 20 — p = 3, 5, 17, 41, 47 give 9², 11², 19², 29², 31², so there are more than four primes: option E. The printed key says one.

The answer is the option letter; ``check`` tests primes below 100000; c is the 21."""
from math import isqrt

PARAMS = {'c': 21}
ANSWER = 'E'
VARIANTS = [{'c': 22}]


def solve(c=21):
    # n² − c must be 20p
    count = 0
    for n in range(1, 400):
        p, rest = divmod(n * n - c, 20)
        count += rest == 0 and p > 1 and all(p % d for d in range(2, isqrt(p) + 1))
    return {1: 'A', 2: 'B', 3: 'C', 4: 'D'}.get(count, 'E' if count else 'ไม่มี')


def check(c=21):
    top = 100000
    sieve = [False, False] + [True] * top
    for p in range(2, isqrt(top) + 1):
        if sieve[p]:
            for q in range(p * p, top, p):
                sieve[q] = False
    count = sum(sieve[p] and isqrt(20 * p + c) ** 2 == 20 * p + c for p in range(2, top))
    return 'ABCD'[count - 1] if 1 <= count <= 4 else 'E' if count else 'ไม่มี'
