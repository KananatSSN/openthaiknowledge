"""ข้อ 6 — m divides 910 − 777 = 133 = 7 · 19; the remainder is prime only for m = 19, n = 17.

``check`` tries every m."""
from math import isqrt

PARAMS = {'a': 777, 'b': 910}
ANSWER = 2
VARIANTS = [{'a': 896, 'b': 1039}, {'a': 200, 'b': 277}]


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def solve(a=777, b=910):
    d = b - a
    (m,) = [m for m in range(1, d + 1) if d % m == 0 and prime(a % m)]
    return m - a % m


def check(a=777, b=910):
    primes = {n for n in range(2, b) if not any(n % d == 0 for d in range(2, n))}
    (gap,) = {m - a % m for m in range(1, b) if a % m == b % m and a % m in primes}
    return gap
