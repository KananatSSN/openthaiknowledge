"""ข้อ 7 — (b − a)^{(d − c)} สำหรับบริเวณในข้อ 5 (R = 1).

In dz dx dy the outer y runs over [−R, R] (b − a = 2R); in dz dy dx the outer x runs
over [−R, 0] (d − c = R). For R = 1 the value is 2¹ = 2.

``check`` finds the outer ranges by scanning sample points of the region.
"""

import math

PARAMS = {"R": 1.0}
ANSWER = 2.0
VARIANTS = [{"R": 2.0}, {"R": 0.5}, {"R": 1.5}]
TOL = 1e-9


def solve(R=1.0):
    return (2 * R) ** R


def check(R=1.0):
    n = 400
    xs, ys = [], []
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = -R + 2 * R * i / n, -R + 2 * R * j / n
            if x <= 0 and x * x + y * y <= R * R:
                xs.append(x)
                ys.append(y)
    return (max(ys) - min(ys)) ** (max(xs) - min(xs)) if math.isfinite(R) else math.nan
