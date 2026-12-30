"""ข้อ 49 — cos²θ/4 + sin²θ/9 = 31/144 gives cos²θ = 3/4, so OB is at −30° and OA at 45°: 75°.

``check`` finds B by bisection; the answer is in degrees and r2 is |OB|²."""
from math import atan2, cos, degrees, pi, sin, sqrt

PARAMS = {'r2': 144 / 31}
ANSWER = 75
VARIANTS = [{'r2': 144 / 21}]


def solve(r2=144 / 31):
    # 5cos²θ = 36/r² − 4
    from math import acos
    return 45 + degrees(acos(sqrt((36 / r2 - 4) / 5)))


def check(r2=144 / 31):
    # B = (2cos t, −3sin t), whose length grows with t
    lo, hi = 0.0, pi / 2
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if (2 * cos(t)) ** 2 + (3 * sin(t)) ** 2 < r2 else (lo, t)
    return degrees(atan2(sqrt(2), sqrt(2)) - atan2(-3 * sin(lo), 2 * cos(lo)))
