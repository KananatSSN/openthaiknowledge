"""ข้อ 15 — Z_{p²} × Z_{q²} has p²q² − φ(p²)φ(q²) − 1 = Z zero divisors (Z = 59): (p, q) = (2, 5) (100 − 2·20 − 1 = 59); Z₇ is a field: 0.

The answer is the count in Z_{p+q}. ``solve`` searches prime pairs with the formula; ``check`` counts zero divisors by brute force
on both rings.
"""

from math import gcd

PARAMS = {"Z": 59}
ANSWER = 0
VARIANTS = [{"Z": 23}, {"Z": 111}, {"Z": 263}]
PRIMES = (2, 3, 5, 7, 11)


def _zd_formula(N):
    return N - sum(1 for a in range(N) if gcd(a, N) == 1) - 1


def solve(Z=59):
    found = {_zd_formula(p + q) for p in PRIMES for q in PRIMES if p < q and _zd_formula(p * p * q * q) == Z}
    return found.pop() if len(found) == 1 else None


def check(Z=59):
    def zd(N):
        return sum(1 for a in range(1, N) if any(a * b % N == 0 for b in range(1, N)))

    found = {zd(p + q) for p in PRIMES for q in PRIMES if p < q and zd(p * p * q * q) == Z}
    return found.pop() if len(found) == 1 else None
