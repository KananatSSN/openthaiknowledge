"""ข้อ 7 — 8x/(1 − 15x²) = 4/3 gives 15x² + 6x − 1 = 0; only the positive root fits: x = (2√6 − 3)/15.

``check`` bisects the increasing left side; the cosine on the right is adj/hyp."""
from math import acos, atan, sqrt

PARAMS = {'adj': 3, 'hyp': 5}
ANSWER = (2 * 6 ** 0.5 - 3) / 15
VARIANTS = [{'adj': 5, 'hyp': 13}]


def solve(adj=3, hyp=5):
    t = sqrt(hyp * hyp - adj * adj) / adj
    # 15t·x² + 8x − t = 0
    return (-8 + sqrt(64 + 60 * t * t)) / (30 * t)


def check(adj=3, hyp=5):
    lo, hi = -10.0, 10.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if atan(3 * x) + atan(5 * x) < acos(adj / hyp) else (lo, x)
    return lo
