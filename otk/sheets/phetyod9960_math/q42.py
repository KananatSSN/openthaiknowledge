"""ข้อ 42 — Factorise 7,137,144; (A, B)·[A, B] = A·B = 250.

``check`` computes the gcd and the lcm of A and B from their common multiples."""
from math import gcd

PARAMS = {'n': 7137144}
ANSWER = 250
VARIANTS = [{'n': 210}]


def solve(n=7137144):
    primes, exps, p = [], [], 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n // p, k + 1
        if k:
            primes.append(p)
            exps.append(k)
        p += 1
    return (primes[3] + primes[2] + primes[1] - primes[0]) * sum(exps)


def check(n=7137144):
    small = [p for p in range(2, 2000) if n % p == 0 and all(p % q for q in range(2, p))]
    rest, count = n, 0
    for p in small:
        while rest % p == 0:
            rest, count = rest // p, count + 1
    assert rest == 1
    A = sum(small[1:4]) - small[0]
    lcm = next(m for m in range(A, A * count + 1, A) if m % count == 0)
    return gcd(A, count) * lcm
