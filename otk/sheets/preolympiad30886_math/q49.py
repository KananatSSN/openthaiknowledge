"""ข้อ 49 — 900 = 4k(k + 16) gives k = 9, whose divisors add to 13.

kx² − 2mx + k + c = 0. ``check`` tries every k."""
import math

PARAMS = {'m': 15, 'c': 16}
ANSWER = 13
VARIANTS = [{'c': 40}, {'m': 12, 'c': 10}, {'m': 10, 'c': 21}]


def solve(m=15, c=16):
    k = (-c + math.isqrt(c * c + 4 * m * m)) // 2
    return sum(d for d in range(1, k + 1) if k % d == 0)


def check(m=15, c=16):
    k = next(k for k in range(1, 1000) if (2 * m) ** 2 - 4 * k * (k + c) == 0)
    total, d = 0, 1
    while d * d <= k:
        if k % d == 0:
            total += d + (k // d if d * d != k else 0)
        d += 1
    return total
