"""ข้อ 29 — 4p = 2012, so the directrix is y = −503 and y = 2555 − 503 = 2052.

``check`` bisects the distance to the focus along the curve; d is the distance."""
from math import hypot

PARAMS = {'d': 2555}
ANSWER = 2052
VARIANTS = [{'d': 1006}]


def solve(d=2555):
    return d - 2012 // 4


def check(d=2555):
    lo, hi = 0.0, 10000.0                              # x − 2012
    for _ in range(200):
        u = (lo + hi) / 2
        lo, hi = (u, hi) if hypot(u, u * u / 2012 - 503) < d else (lo, u)
    return round(lo * lo / 2012, 6)
