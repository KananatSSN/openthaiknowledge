"""ข้อ 6 — √(180 − √x) = p prime needs √x = 180 − p² a whole number ≥ 0, so p ∈ {2, 3, 5, 7, 11, 13}: 6 values of x.

The answer is the count. ``check`` tries every x = s² for s = 0…N.
"""

from math import isqrt

PARAMS = {"N": 180}
ANSWER = 6
VARIANTS = [{"N": 50}, {"N": 400}, {"N": 4}]


def _prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def solve(N=180):
    return sum(1 for p in range(2, isqrt(N) + 1) if _prime(p))


def check(N=180):
    out = 0
    for s in range(N + 1):
        v = N - s
        r = isqrt(v)
        out += r * r == v and _prime(r)
    return out
