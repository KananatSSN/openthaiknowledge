"""ข้อ 8 — f = x² − kx (x ≠ 1), f(1) = m (m = 3): continuity at 1 needs 1 − k = m, so k = 1 − m = −2.

The answer is −2. ``check`` bisects on the gap between lim_{x→1} f and f(1).
"""

PARAMS = {"m": 3.0}
ANSWER = -2.0
VARIANTS = [{"m": 0.0}, {"m": -1.0}, {"m": 5.0}]
TOL = 1e-9


def solve(m=3.0):
    return 1 - m


def check(m=3.0):
    def gap(k):
        return ((1 + 1e-7) ** 2 - k * (1 + 1e-7) + (1 - 1e-7) ** 2 - k * (1 - 1e-7)) / 2 - m

    lo, hi = -100.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(lo) * gap(mid) > 0 else (lo, mid)
    return (lo + hi) / 2
