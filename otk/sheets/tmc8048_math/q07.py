"""ข้อ 7 — 2556 = 2² · 3² · 71, so N = 71, a prime number.

``check`` searches N and tests the options; n is the 2556."""
from math import isqrt

PARAMS = {'n': 2556}
ANSWER = 'ข'
VARIANTS = [{'n': 2550}]


def solve(n=2556):
    N, p = 1, 2
    while n > 1:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        N *= p ** (e % 2)
        p += 1
    prime = N > 1 and all(N % d for d in range(2, isqrt(N) + 1))
    return ', '.join(k for k, ok in zip('กขคงจ', (N % 2 == 0, prime, N % 3 == 0, N % 5 == 0, N % 7 == 0)) if ok)


def check(n=2556):
    N = 1
    while isqrt(n * N) ** 2 != n * N:
        N += 1
    good = (N % 2 == 0, sum(N % d == 0 for d in range(1, N + 1)) == 2, N % 3 == 0, N % 5 == 0, N % 7 == 0)
    return ', '.join(k for k, ok in zip('กขคงจ', good) if ok)
