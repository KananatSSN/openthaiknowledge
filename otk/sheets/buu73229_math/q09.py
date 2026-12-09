"""ข้อ 9 — f = x² − 1 (x < a), k x (x ≥ a), a = 2: continuity needs a² − 1 = k a, so k = (a² − 1)/a = 3/2.

The answer is 3/2. ``check`` solves the one-sided match for k by bisection.
"""

PARAMS = {"a": 2.0}
ANSWER = 1.5
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]
TOL = 1e-8


def solve(a=2.0):
    return (a * a - 1) / a


def check(a=2.0):
    def gap(k):
        return ((a - 1e-12) ** 2 - 1) - k * a

    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(lo) * gap(mid) > 0 else (lo, mid)
    return (lo + hi) / 2
