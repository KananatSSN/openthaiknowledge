"""ข้อ 8 — πR² − 5πr² = 41 · 4πr² gives R² = 169r², so the big circumference is 13 times a small one.

The answer is R/r. ``check`` bisects R."""

PARAMS = {'k': 41, 'holes': 5, 'ref': 4}
ANSWER = 13.0
VARIANTS = [{'k': 11}, {'k': 1}, {'k': 29}]
TOL = 1e-9


def solve(k=41, holes=5, ref=4):
    return (k * ref + holes) ** 0.5


def check(k=41, holes=5, ref=4):
    import math
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.pi * m * m - holes * math.pi < k * ref * math.pi else (lo, m)
    return lo
