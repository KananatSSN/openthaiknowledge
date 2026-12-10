"""ข้อ 4.3 — Z_p × Z₄ has 4p − φ(p)φ(4) − 1 = 4p − 2(p − 1) − 1 = 2p + 1 zero divisors; 2p + 1 = 35 gives p = 17.

The answer is p. ``check`` searches primes and counts zero divisors by brute force.
"""

from math import gcd

PARAMS = {"Z": 35}
ANSWER = 17
VARIANTS = [{"Z": 11}, {"Z": 15}, {"Z": 7}]


def solve(Z=35):
    return (Z - 1) // 2


def check(Z=35):
    for p in range(2, 60):
        if all(p % q for q in range(2, p)):
            els = [(a, b) for a in range(p) for b in range(4)]
            zd = sum(1 for (a, b) in els if (a, b) != (0, 0) and (gcd(a, p) > 1 or gcd(b, 4) > 1)
                     and any((a * c) % p == 0 and (b * d) % 4 == 0 for c, d in els if (c, d) != (0, 0)))
            if zd == Z:
                return p
    return None
