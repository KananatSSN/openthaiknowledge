"""ข้อ 22 — กระดาษพื้นที่ A = 1200 in², ขอบบน/ล่าง m = 2, ขอบข้าง s = 1.5: printed area (w − 2s)(A/w − 2m), whose derivative
2sA/w² − 2m vanishes at w = √(sA/m) = 30, h = A/w = 40: กว้าง 30 นิ้ว สูง 40 นิ้ว.

The answer is (w, h). ``check`` maximizes the printed area by golden-section search.
"""

import math

PARAMS = {"A": 1200.0, "m": 2.0, "s": 1.5}
ANSWER = (30.0, 40.0)
VARIANTS = [{"A": 600.0}, {"m": 1.0}, {"s": 3.0, "m": 0.5}]
TOL = 1e-6


def solve(A=1200.0, m=2.0, s=1.5):
    w = math.sqrt(s * A / m)
    return (w, A / w)


def check(A=1200.0, m=2.0, s=1.5):
    def printed(w):
        return (w - 2 * s) * (A / w - 2 * m)

    lo, hi = 2 * s, A / (2 * m)
    g = (math.sqrt(5) - 1) / 2
    for _ in range(300):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if printed(m1) > printed(m2) else (m1, hi)
    w = (lo + hi) / 2
    return (w, A / w)
