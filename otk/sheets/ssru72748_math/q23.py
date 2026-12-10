"""ข้อ 16.1 — Z_pq (p > q primes) has p + q − 2 nonzero zero divisors, so pq − (p + q − 2) = pq − N non-zero-divisors (counting 0, N = 11):
p + q = 13, so (p, q) = (11, 2); Z₁₂₁ × Z₄ has 484 − φ(121)φ(4) − 1 = 484 − 220 − 1 = 263 zero divisors.

The answer is the count. ``check`` searches the primes by brute force and counts zero divisors in Z_{p²} × Z_{q²} directly.
"""

from math import gcd

PARAMS = {"N": 11}
ANSWER = 263
VARIANTS = [{"N": 3}, {"N": 5}, {"N": 7}]
NOTE = "The key's count of non-zero-divisors includes 0; read that way, p + q = 13."


def solve(N=11):
    s = N + 2
    pairs = [(p, s - p) for p in range(2, s) if s - p < p and all(p % r for r in range(2, p)) and all((s - p) % r for r in range(2, s - p))]
    (p, q), = pairs
    m, n = p * p, q * q
    units = sum(1 for a in range(m) if gcd(a, m) == 1) * sum(1 for b in range(n) if gcd(b, n) == 1)
    return m * n - units - 1


def check(N=11):
    primes = [r for r in range(2, 40) if all(r % t for t in range(2, r))]
    found = set()
    for p in primes:
        for q in primes:
            if p > q:
                M = p * q
                nzd = sum(1 for a in range(M) if not (a and any(a * b % M == 0 for b in range(1, M))))
                if nzd == M - N:
                    m, n = p * p, q * q
                    els = [(a, b) for a in range(m) for b in range(n)]
                    zd = sum(1 for (a, b) in els if (a, b) != (0, 0) and (gcd(a, m) > 1 or gcd(b, n) > 1)
                             and any((a * c) % m == 0 and (b * d) % n == 0 for c, d in [(m // gcd(a, m) % m, 0), (0, n // gcd(b, n) % n)]
                                     if (c, d) != (0, 0)))
                    found.add(zd)
    return found.pop() if len(found) == 1 else None
