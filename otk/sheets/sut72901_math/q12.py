"""ข้อ 12 — รัศมี √(D²/4 + E²/4 + F²/4 − G) = √(5 + 1 + 12 − 16) = √2. ``check`` bisects along a ray from the center."""

import math

from . import q11

PARAMS = {"D": 2 * math.sqrt(5), "E": 2.0, "F": -4 * math.sqrt(3), "G": 16.0}
ANSWER = math.sqrt(2)
VARIANTS = [{"G": 10.0}, {"E": 4.0}, {"D": 4.0, "G": 0.0}]
TOL = 1e-9


def solve(D=2 * math.sqrt(5), E=2.0, F=-4 * math.sqrt(3), G=16.0):
    return math.sqrt((D * D + E * E + F * F) / 4 - G)


def check(D=2 * math.sqrt(5), E=2.0, F=-4 * math.sqrt(3), G=16.0):
    c = q11.check(D, E, F, G)
    u = (0.6, 0.0, 0.8)

    def side(r):
        x, y, z = (a + r * b for a, b in zip(c, u))
        return x * x + y * y + z * z + D * x + E * y + F * z + G

    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if side(mid) < 0 else (lo, mid)
    return (lo + hi) / 2
