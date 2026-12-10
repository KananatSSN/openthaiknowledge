"""ข้อ 1 — which statement about positive integers a, b, c is false? (2) φ(ab) = φ(a)φ(b) needs gcd(a, b) = 1 (φ(2·2) = 2 ≠ 1).

Each statement is tested for every a, b, c ≤ N. ``solve`` uses math.gcd, φ from the factorization and extended Euclid; ``check`` uses
brute force (common divisors by search, φ by counting, x, y by search). The answer is the tuple of false options.
"""

import math

PARAMS = {"N": 12}
ANSWER = (2,)
VARIANTS = [{"N": 1}, {"N": 5}, {"N": 8}]


def _phi(n):
    out, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            out -= out // p
            while m % p == 0:
                m //= p
        p += 1
    return out - out // m if m > 1 else out


def _bezout(a, b):
    if b == 0:
        return (1, 0)
    x, y = _bezout(b, a % b)
    return (y, x - (a // b) * y)


def _false(N, gcd, phi, bez):
    rng = range(1, N + 1)
    stmts = {
        1: all(b * c % a == 0 for a in rng for b in rng for c in rng if b % a == 0 and c % a == 0),
        2: all(phi(a * b) == phi(a) * phi(b) for a in rng for b in rng),
        3: all(gcd(a, b) == a for a in rng for b in rng if b % a == 0),
        4: all(c % a == 0 for a in rng for b in rng for c in rng if b * c % a == 0 and gcd(a, b) == 1),
        5: all(bez(a, b) for a in rng for b in rng),
    }
    return tuple(k for k, v in stmts.items() if not v)


def solve(N=12):
    def bez(a, b):
        x, y = _bezout(a, b)
        return a * x + b * y == math.gcd(a, b)

    return _false(N, math.gcd, _phi, bez)


def check(N=12):
    def gcd(a, b):
        return max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)

    def phi(n):
        return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

    def bez(a, b):
        g = gcd(a, b)
        return any(a * x + b * y == g for x in range(-b, b + 1) for y in range(-a, a + 1))

    return _false(N, gcd, phi, bez)
