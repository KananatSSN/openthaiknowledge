"""ข้อ 18–20 — ∫_{−2}^{2} 1/√|p − qx| dx (p = 1, q = 2) แยกที่ c = p/q = 1/2: |p − qx| = p − qx ทางซ้าย, qx − p ทางขวา.

ข้อ 18: c = 1/2. ``check`` bisects p − qx = 0.
"""

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = 0.5
VARIANTS = [{"p": 2.0}, {"q": 4.0}, {"p": -1.0, "q": 3.0}]
TOL = 1e-9


def solve(p=1.0, q=2.0):
    return p / q


def check(p=1.0, q=2.0):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if (p - q * lo) * (p - q * mid) <= 0 else (mid, hi)
    return (lo + hi) / 2
