"""ข้อ 24 — σ(2⁸ · 3⁴ · 5² · 7) = 511 · 121 · 31 · 8, with the primes 7, 73, 11, 31 and 2: 71 is missing.

``check`` adds the divisors; n is the number of the factorial."""
from math import factorial

PARAMS = {'n': 10}
ANSWER = '71'
VARIANTS = [{'n': 9}]


def solve(n=10):
    S = 1
    for p in (2, 3, 5, 7):
        e, q = 0, p
        while q <= n:
            e += n // q
            q *= p
        S *= (p ** (e + 1) - 1) // (p - 1)
    return ', '.join(str(p) for p in (7, 11, 31, 71, 73) if S % p)


def check(n=10):
    N = factorial(n)
    S, d = 0, 1
    while d * d <= N:
        if N % d == 0:
            S += d + (N // d if d * d != N else 0)
        d += 1
    return ', '.join(str(p) for p in (7, 11, 31, 71, 73) if S % p)
