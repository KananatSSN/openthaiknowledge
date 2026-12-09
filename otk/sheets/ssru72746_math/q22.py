"""ข้อ 16.1 — Z_n a domain (n prime), n < p prime, and Z_{np} has np − (n − 1)(p − 1) − 1 = n + p − 2 = Z zero divisors (Z = 6): n + p = 8,
n = 3, p = 5; Z₈ has 8 − φ(8) − 1 = 3 zero divisors.

The answer is the count in Z_{n+p}. ``check`` searches primes n < p < 60 for the given count by brute force and counts in Z_{n+p}.
"""

from math import gcd

PARAMS = {"Z": 6}
ANSWER = 3
VARIANTS = [{"Z": 3}, {"Z": 8}, {"Z": 10}]


def solve(Z=6):
    N = Z + 2
    return N - sum(1 for a in range(1, N + 1) if gcd(a, N) == 1) - 1


def check(Z=6):
    def zd(N):
        return sum(1 for a in range(1, N) if any(a * b % N == 0 for b in range(1, N)))

    primes = [q for q in range(2, 60) if all(q % r for r in range(2, q))]
    found = {zd(n + p) for n in primes for p in primes if n < p and zd(n * p) == Z}
    return found.pop() if len(found) == 1 else None
