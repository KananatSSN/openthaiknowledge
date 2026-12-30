"""ข้อ 13 — (5n + 9)(2n − 7) is prime only for 2n − 7 = 1: 29.

``check`` tests many n; c is the 63."""
from math import isqrt

PARAMS = {'c': 63}
ANSWER = 29
VARIANTS = [{'c': 20}]


def solve(c=63):
    d = isqrt(289 + 40 * c)                  # the roots are (17 + d)/20 and (17 - d)/20
    for n in range(1, 50):
        v = 10 * n * n - 17 * n - c
        if v > 1 and all(v % k for k in range(2, isqrt(v) + 1)) and n < (17 + d) / 20 + 2:
            return v
    return None


def check(c=63):
    def prime(v):
        return v > 1 and all(v % k for k in range(2, int(v ** 0.5) + 1))
    out = {10 * n * n - 17 * n - c for n in range(1, 400) if prime(10 * n * n - 17 * n - c)}
    return out.pop() if len(out) == 1 else None

