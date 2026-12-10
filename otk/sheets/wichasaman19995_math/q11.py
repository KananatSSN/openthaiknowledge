"""ข้อ 11 — the right side is ≤ 0, so x < 0 and −x² < −|5x − 14| = 5x − 14; x² + 5x − 14 > 0 gives x < −7.

The answer is b, the solution set being (−∞, b). ``check`` bisects for the edge of the set itself."""

import math

PARAMS = {'p': 5, 'q': 14}
ANSWER = -7
TOL = 1e-8
VARIANTS = [{'p': 3, 'q': 10}, {'p': 1, 'q': 6}, {'p': 4, 'q': 5}]


def solve(p=5, q=14):
    # For x < 0 (and q > 0): |px − q| = q − px, and x² > q − px.
    return (-p - math.sqrt(p * p + 4 * q)) / 2


def check(p=5, q=14):
    holds = lambda x: x * abs(x) < -abs(p * x - q)
    assert not any(holds(x / 10) for x in range(0, 1000))    # nothing at x ≥ 0
    lo, hi = -1000.0, 0.0
    assert holds(lo) and not holds(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if holds(mid) else (lo, mid)
    return lo
