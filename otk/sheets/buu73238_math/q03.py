"""ข้อ 3 — x = 1 + 2t, y = 1 + 5t, z = 3t meets x + y + z = d (d = 2) where 2 + 10t = d: t = 0, the point (1, 1, 0).

The answer is the point. ``check`` bisects on t for the sign change of x + y + z − d.
"""

PARAMS = {"d": 2.0}
ANSWER = (1.0, 1.0, 0.0)
VARIANTS = [{"d": 12.0}, {"d": -8.0}, {"d": 7.0}]
TOL = 1e-9


def line(t):
    return (1 + 2 * t, 1 + 5 * t, 3 * t)


def solve(d=2.0):
    return line((d - 2) / 10)


def check(d=2.0):
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sum(line(mid)) < d else (lo, mid)
    return line((lo + hi) / 2)
