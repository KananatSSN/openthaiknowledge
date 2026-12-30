"""ข้อ 21 — 25p = (n − 8)(n + 8): n = 33 gives p = 41, the smallest prime, and 4 − 1 = 3.

``check`` tries the primes one after another; c is the 64."""
from math import isqrt

PARAMS = {'c': 64}
ANSWER = 3
VARIANTS = [{'c': 36}]


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def solve(c=64):
    n = isqrt(c) + 1
    while (n * n - c) % 25 or not prime((n * n - c) // 25):
        n += 1
    p = (n * n - c) // 25
    return abs(p // 10 % 10 - p % 10)


def check(c=64):
    p = 2
    while not (prime(p) and isqrt(25 * p + c) ** 2 == 25 * p + c):
        p += 1
    a, b = str(p)[-2:].zfill(2)
    return abs(int(a) - int(b))

