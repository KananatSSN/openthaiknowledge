"""ข้อ 16 — d ∈ {7, 14, 21} faulty bulbs per box; P + Q = ((25 − d)² + d²)/625 is largest at d = 21: 457/625.

The answer is the maximum for boxes of N bulbs and multiples of k. ``check`` simulates every pair of draws."""

from fractions import Fraction

PARAMS = {'N': 25, 'k': 7}
ANSWER = 0.7312
VARIANTS = [{'k': 5}, {'N': 30}, {'N': 20, 'k': 3}]


def solve(N=25, k=7):
    best = max(Fraction((N - d) ** 2 + d * d, N * N) for d in range(k, N + 1, k))
    v = best
    return int(v) if v.denominator == 1 else float(v)


def check(N=25, k=7):
    best = None
    for d in range(1, N + 1):
        if d % k:
            continue
        box = [1] * d + [0] * (N - d)
        same = sum(1 for x in box for y in box if x == y)
        v = Fraction(same, N * N)
        best = v if best is None or v > best else best
    v = best
    return int(v) if v.denominator == 1 else float(v)
