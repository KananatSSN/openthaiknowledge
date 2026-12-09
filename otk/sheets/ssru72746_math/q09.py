"""ข้อ 9 — Z₁₆ × Z₂₅ (≅ Z₄₀₀): the zero divisors are the nonzero non-units, 400 − φ(16)φ(25) − 1 = 400 − 160 − 1 = 239.

The answer is the count. ``check`` searches for a nonzero partner of each nonzero pair.
"""

from math import gcd

PARAMS = {"m": 16, "n": 25}
ANSWER = 239
VARIANTS = [{"m": 4, "n": 9}, {"m": 2, "n": 3}, {"m": 6, "n": 4}]


def solve(m=16, n=25):
    units = sum(1 for a in range(m) if gcd(a, m) == 1) * sum(1 for b in range(n) if gcd(b, n) == 1)
    return m * n - units - 1


def check(m=16, n=25):
    els = [(a, b) for a in range(m) for b in range(n)]
    return sum(1 for x in els if x != (0, 0) and any(y != (0, 0) and x[0] * y[0] % m == 0 and x[1] * y[1] % n == 0 for y in els))
