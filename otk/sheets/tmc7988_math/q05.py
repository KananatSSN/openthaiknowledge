"""ข้อ 5 — ∠EFB = ∠CFD = ∠ADF = x and in the triangle AGD: 45 + x + x = 180, so x = 67.5.

``check`` moves F along BC until the two angles agree; corner is ∠CAD."""
from math import atan2, degrees, radians, tan

PARAMS = {'corner': 45}
ANSWER = 67.5
TOL = 1e-6
VARIANTS = [{'corner': 40}]


def solve(corner=45):
    return (180 - corner) / 2


def check(corner=45):
    # the rectangle has AD = 1 and AB = tan(corner); D = (0, 1), F = (w, f)
    w = tan(radians(corner))
    lo, hi = 1e-9, 1 - 1e-9
    for _ in range(200):
        f = (lo + hi) / 2
        x = degrees(atan2(w, 1 - f))                            # the angle CFD
        slope = (f - 1) / w                                     # G on AC: y = t, x = wt, and y = 1 + slope·x
        t = 1 / (1 - slope * w)
        gx, gy = w * t, t
        a = degrees(atan2(1 - gy, -gx)) - degrees(atan2(-gy, -gx))
        a = abs(a) if abs(a) < 180 else 360 - abs(a)
        lo, hi = (f, hi) if x < a else (lo, f)
    return x

