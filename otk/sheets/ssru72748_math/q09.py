"""ข้อ 9 — zero divisors of Z₂₀₂₅: the nonzero non-units, 2025 − φ(2025) − 1 = 2025 − 1080 − 1 = 944.

The answer is the count. ``check`` searches each nonzero element for a nonzero partner.
"""

from math import gcd

PARAMS = {"n": 2025}
ANSWER = 944
VARIANTS = [{"n": 12}, {"n": 49}, {"n": 100}]


def solve(n=2025):
    return n - sum(1 for a in range(1, n) if gcd(a, n) == 1) - 1


def check(n=2025):
    return sum(1 for a in range(1, n) if any(a * b % n == 0 for b in range(1, n)))
