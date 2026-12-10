"""ข้อ 16 — p(x) = q(x − 1) with q(t) = t³ − 2023t² − 1, so p(1) + p(−1) = q(0) + q(−2) = −1 − 8101 = −8102 and the answer is 8102.

The answer is |p(1) + p(−1)| for t³ − kt² − 1. ``check`` takes the roots with numpy and builds p."""

PARAMS = {'k': 2023}
ANSWER = 8102
VARIANTS = [{'k': 5}, {'k': 100}, {'k': 1}]
TOL = 1e-6


def solve(k=2023):
    q = lambda t: t ** 3 - k * t * t - 1
    return abs(q(0) + q(-2))


def check(k=2023):
    import numpy as np
    r = np.roots([1, -k, 0, -1])
    p = lambda x: np.prod([x - ri - 1 for ri in r])
    v = abs(complex(p(1) + p(-1)).real)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
