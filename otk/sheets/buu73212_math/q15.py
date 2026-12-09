"""ข้อ 15 — f = k/(x + 3) (x > a), (x + 3)/2 (x ≤ a), a = 2: continuity needs k/(a + 3) = (a + 3)/2, so k = (a + 3)²/2 = 25/2.

The answer is 25/2. ``check`` solves the one-sided-limit match for k by bisection.
"""

PARAMS = {"a": 2.0}
ANSWER = 12.5
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": 5.0}]
TOL = 1e-8


def solve(a=2.0):
    return (a + 3) ** 2 / 2


def check(a=2.0):
    def gap(k):
        return k / (a + 1e-12 + 3) - (a + 3) / 2

    lo, hi = -1e3, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(lo) * gap(mid) > 0 else (lo, mid)
    return (lo + hi) / 2
