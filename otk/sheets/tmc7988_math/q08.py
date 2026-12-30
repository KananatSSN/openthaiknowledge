"""ข้อ 8 — 2022 = 2 · 3 · 337 has the prime 337 > 100; the primes of the other numbers are small enough.

``check`` divides; n is the 100."""
from math import factorial

PARAMS = {'n': 100}
ANSWER = 2022
VARIANTS = [{'n': 45}]


def solve(n=100):
    def whole(v):
        p = 2
        while v > 1:
            e = 0
            while v % p == 0:
                v, e = v // p, e + 1
            m, have = n, 0
            while e and m:
                m //= p
                have += m
            if e > have:
                return False
            p += 1
        return True
    bad = [v for v in range(2021, 2026) if not whole(v)]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(n=100):
    bad = [v for v in range(2021, 2026) if factorial(n) % v]
    return bad[0] if len(bad) == 1 else tuple(bad)

