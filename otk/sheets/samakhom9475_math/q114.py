"""ข้อ 114 — Multiplying by cos x gives cos 3x = 1/√2, so x = π/12, 7π/12, 9π/12: sum 17π/12.

``check`` bisects between sign changes; s is the sign in front of sec x."""
from math import cos, pi, sqrt

PARAMS = {'s': -1}
ANSWER = 17 * pi / 12
VARIANTS = [{'s': 1}]


def solve(s=-1):
    # s = 1: 3x = 3π/4, 5π/4, 11π/4
    return (17 if s < 0 else 19) * pi / 12


def check(s=-1):
    def gap(x):
        return (3 * sqrt(2) - 4 * sqrt(2) * cos(x) ** 2) * cos(x) - s
    total, n = 0, 997
    for k in range(n):
        lo, hi = pi * k / n, pi * (k + 1) / n
        if gap(lo) * gap(hi) < 0:
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (lo, x) if gap(lo) * gap(x) <= 0 else (x, hi)
            total += lo
    return total
