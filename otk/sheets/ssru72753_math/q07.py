"""ข้อ 1.7 — Z₂₅₀₀ has φ(2500) = 2500·(1/2)(4/5) = 1000 generators.

The answer is the count. ``check`` counts k with gcd(k, n) = 1 by Euclid.
"""

PARAMS = {"n": 2500}
ANSWER = 1000
VARIANTS = [{"n": 12}, {"n": 97}, {"n": 360}]


def solve(n=2500):
    out, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            out -= out // p
            while m % p == 0:
                m //= p
        p += 1
    return out - out // m if m > 1 else out


def check(n=2500):
    def g(a, b):
        while b:
            a, b = b, a % b
        return a

    return sum(1 for k in range(1, n + 1) if g(k, n) == 1)
