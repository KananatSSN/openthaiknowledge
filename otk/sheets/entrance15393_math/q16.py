"""ข้อ 16 — 2θ = 7π/4, tan θ = 1 − √2 and tan 2θ = −1: 1 + (3 − 2√2) + 1.

``check`` bisects for θ."""
from math import cos, pi, sqrt, tan

PARAMS = {'second': True}                       # 3π/4 ≤ θ ≤ π, or 0 ≤ θ ≤ π/4
ANSWER = 5 - 2 * sqrt(2)
VARIANTS = [{'second': False}]


def solve(second=True):
    t = 1 - sqrt(2) if second else sqrt(2) - 1
    return 1 + t * t + (1 if second else -1)


def check(second=True):
    lo, hi = (3 * pi / 4, pi) if second else (0.0, pi / 4)
    for _ in range(100):
        m = (lo + hi) / 2
        low = cos(m) ** 2 - (1 - cos(m) ** 2) < 1 / sqrt(2)
        lo, hi = (m, hi) if low == second else (lo, m)
    t = tan(lo)
    return 1 + t * t - 2 * t / (1 - t * t)
