"""ข้อ 1 — 80999999 = 9000² − 1 = 8999 · 9001, both prime, so q = 9001 with the digit sum 10.

``check`` divides by the odd numbers; m is the 9000."""
from math import isqrt

PARAMS = {'m': 9000}
ANSWER = 10
VARIANTS = [{'m': 12}]


def solve(m=9000):
    assert all(n % d for n in (m - 1, m + 1) for d in range(2, isqrt(n) + 1))
    return sum(map(int, str(m + 1)))


def check(m=9000):
    n = m * m - 1
    p = next(d for d in range(3, n, 2) if n % d == 0)
    return sum(map(int, str(n // p)))

