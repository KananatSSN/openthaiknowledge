"""ข้อ 15 — 1 ≥ 2/(3a²b²), so ab is smallest when a⁴ = 2 and 9b⁴ = 2; then a² + 9b² = √2 + 3√2 = 4√2.

``check`` searches the smallest ab numerically; k is the 9 in 9b⁴."""
from math import sqrt

PARAMS = {'k': 9}
ANSWER = 4 * sqrt(2)
TOL = 1e-4
VARIANTS = [{'k': 4}]


def solve(k=9):
    return sqrt(2) + 9 * sqrt(2 / k)


def check(k=9):
    def b2(a2):                                             # b² from a²
        return 1 / sqrt(k * (1 - 1 / a2 ** 2))
    lo, hi = 1.0001, 20.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if p * b2(p) < q * b2(q) else (p, hi)
    return lo + 9 * b2(lo)

