"""ข้อ 12 — for x ≥ 0: x² − 25 ≥ −9, x ≥ 4 (4 … 10, seven); for x < 0: −(x + 5)² ≥ −9, −8 ≤ x ≤ −2 (seven): 14.

The answer is |A ∩ B| for integers in [−N, N] with (x + p)(|x| − p) ≥ −c. ``check`` tests every integer."""

import math

PARAMS = {'N': 10, 'p': 5, 'c': 9}
ANSWER = 14
VARIANTS = [{'c': 16}, {'p': 3, 'c': 4}, {'N': 20, 'p': 6, 'c': 30}]


def solve(N=10, p=5, c=9):
    pos = sum(1 for x in range(0, N + 1) if x * x >= p * p - c)          # x ≥ 0: x² ≥ p² − c
    r = math.isqrt(c)                                                     # x < 0: (x + p)² ≤ c
    neg = sum(1 for x in range(-p - r, -p + r + 1) if -N <= x < 0)
    return pos + neg


def check(N=10, p=5, c=9):
    return sum(1 for x in range(-N, N + 1) if (x + p) * (abs(x) - p) >= -c)
