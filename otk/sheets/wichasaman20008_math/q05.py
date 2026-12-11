"""ข้อ 5 — with u = 3ˣ, u + 9/u = 4√3, i.e. u² − 4√3u + 9 = 0 (two positive roots, u₁u₂ = 9): the x's add to
log₃ 9 = 2.

3ˣ + 3^(k − x) = R. ``check`` bisects the original equation for each root."""
import math

PARAMS = {'k': 2, 'R': 4 * math.sqrt(3)}
ANSWER = 2
TOL = 1e-9
VARIANTS = [{'k': 3, 'R': 28}, {'k': 1, 'R': 4}, {'k': 4, 'R': 20}]


def solve(k=2, R=4 * math.sqrt(3)):
    if R * R - 4 * 3 ** k <= 0:
        return None
    return k


def check(k=2, R=4 * math.sqrt(3)):
    h = lambda x: 3 ** x + 3 ** (k - x) - R
    xs = [-30 + j / 100 for j in range(6001)]
    roots = []
    for lo, hi in zip(xs, xs[1:]):
        if h(lo) == 0:
            roots.append(lo)
        elif h(lo) * h(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if h(lo) * h(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return sum(roots)
