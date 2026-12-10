"""ข้อ 4 — 1131 = 3 · 13 · 29, so a + b = 32 and gcd(32, 2568) = 8.

The answer is the gcd. ``check`` finds the prime factors by trial and the gcd by Euclid's subtraction."""

PARAMS = {'n': 1131, 'm': 2568}
ANSWER = 8
VARIANTS = [{'n': 1001}, {'m': 2000}, {'n': 221, 'm': 90}]


def solve(n=1131, m=2568):
    from math import gcd
    ps, x, p = [], n, 2
    while x > 1:
        while x % p == 0:
            ps.append(p)
            x //= p
        p += 1
    return gcd(max(ps) + min(ps), m)


def check(n=1131, m=2568):
    primes = [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
    a, b = max(primes) + min(primes), m
    while a != b:
        a, b = (a - b, b) if a > b else (a, b - a)
    return a
