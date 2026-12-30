"""ข้อ 26 — The product is q² − p² = 10197. Odd primes would give a multiple of 8, so p = 2 and q = 101: 4 + 10201 = 10205.

``check`` computes the product from the roots; n is the 10197."""
from math import isqrt, sqrt

PARAMS = {'n': 10197}
ANSWER = 10205
VARIANTS = [{'n': 957}]


def solve(n=10197):
    q = isqrt(n + 4)
    assert q * q == n + 4 and all(q % d for d in range(2, q))
    return 4 + q * q


def check(n=10197):
    primes = [p for p in range(2, 120) if all(p % d for d in range(2, p))]
    found = set()
    for p in primes:
        for q in primes:
            if q > p:
                rp, rq = sqrt(p * p - 4), sqrt(q * q - 4)
                a, b, c, d = (-p + rp) / 2, (-p - rp) / 2, (-q + rq) / 2, (-q - rq) / 2
                if abs((a - c) * (b - c) * (a + d) * (b + d) - n) < 1e-3:
                    found.add(p * p + q * q)
    return found.pop() if len(found) == 1 else None

