"""ข้อ 2 — 1209991 = 1100² − 3² = 1097 · 1103, so the sum is 2200.

``check`` divides by trial; n is the product."""
from math import isqrt

PARAMS = {'n': 1209991}
ANSWER = 2200
VARIANTS = [{'n': 10403}]


def solve(n=1209991):
    m = isqrt(n) + 1
    while isqrt(m * m - n) ** 2 != m * m - n:
        m += 1
    return 2 * m


def check(n=1209991):
    p = next(d for d in range(2, n) if n % d == 0)
    q = n // p
    assert all(q % d for d in range(2, isqrt(q) + 1))
    return p + q
