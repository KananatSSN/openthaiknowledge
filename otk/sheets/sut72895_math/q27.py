"""ข้อ 27 — จุดที่ L: (1, 1, 0) + t⟨2, 5, 3⟩ ตัดระนาบ x + y + z = d (d = 2): t = (d − 2)/10 = 0 at (1, 1, 0).

``check`` bisects the plane equation along the line.
"""

PARAMS = {"d": 2.0}
ANSWER = (1.0, 1.0, 0.0)
VARIANTS = [{"d": 12.0}, {"d": -8.0}, {"d": 7.0}]
TOL = 1e-9


def _point(t):
    return (1 + 2 * t, 1 + 5 * t, 3 * t)


def solve(d=2.0):
    return _point((d - 2) / 10)


def check(d=2.0):
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sum(_point(mid)) < d else (lo, mid)
    return _point((lo + hi) / 2)
