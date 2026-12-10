"""ข้อ 6 — Z₃₅ ≅ Z_p × Z_{p−2} needs p(p − 2) = 35 with gcd(p, p − 2) = 1: p = 7.

The answer is p. ``check`` searches p by brute force, confirming Z_p × Z_{p−2} has an element of order N.
"""

import math

PARAMS = {"N": 35}
ANSWER = 7
VARIANTS = [{"N": 15}, {"N": 63}, {"N": 143}]


def solve(N=35):
    p = 1 + math.isqrt(N + 1)                           # p² − 2p − N = 0
    return p if p * (p - 2) == N and math.gcd(p, p - 2) == 1 else None


def check(N=35):
    for p in range(3, N + 3):
        if p * (p - 2) == N:
            m, n = p, p - 2
            best = max(math.lcm(m // math.gcd(a, m), n // math.gcd(b, n)) for a in range(m) for b in range(n))
            return p if best == N else None
    return None
