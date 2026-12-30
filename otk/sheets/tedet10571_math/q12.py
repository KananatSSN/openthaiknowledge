"""ข้อ 12 — 730 · 728 = 729² − 1 = 3¹² − 1.

``check`` tests all bases; b is the 73."""
from math import isqrt

PARAMS = {'b': (73, 728)}
ANSWER = 36
VARIANTS = [{'b': (8, 82)}]


def solve(b=(73, 728)):
    v = 10 * b[0] * b[1] + 1
    root = isqrt(v)
    p = next(p for p in range(2, root + 1) if root % p == 0)
    n = 0
    while v > 1:
        v //= p
        n += 1
    return min(p ** d * (n // d) for d in range(1, n) if n % d == 0)


def check(b=(73, 728)):
    v = 2 * 5 * b[0] * b[1] + 1
    return min(a * n for a in range(2, 2000) for n in range(2, 40) if a ** n == v)

