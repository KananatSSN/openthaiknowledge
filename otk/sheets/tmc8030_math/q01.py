"""ข้อ 1 — 2022 = 2 · 3 · 337 with the prime 337 > 100; the others contain only primes up to 47.

``check`` divides 100! itself; n is the 100."""
from math import factorial

PARAMS = {'n': 100}
ANSWER = (2022,)
VARIANTS = [{'n': 46}]


def solve(n=100):
    def fits(v):
        p = 2
        while v > 1:
            e = 0
            while v % p == 0:
                v //= p
                e += 1
            m, have = n, 0
            while m:
                m //= p
                have += m
            if e > have:
                return False
            p += 1
        return True
    return tuple(v for v in (2025, 2024, 2023, 2022, 2021) if not fits(v))


def check(n=100):
    f = factorial(n)
    return tuple(v for v in (2025, 2024, 2023, 2022, 2021) if f % v)
