"""ข้อ 4 — ∠C = ∠BDC = 2x and ∠DBC = x, so 5x = 180°: ∠ADB = 108° and ∠ACB = 72°, 3 : 2.

``check`` bisects the angle with coordinates; other is the corner whose angle ∠ADB is compared with."""
from math import atan2, cos, degrees, hypot, radians, sin

PARAMS = {'other': 'C'}
ANSWER = 1.5
VARIANTS = [{'other': 'A'}]


def solve(other='C'):
    x = 180 / 5
    return 3 * x / {'C': 2 * x, 'A': 180 - 4 * x}[other]


def check(other='C'):
    lo, hi = 1.0, 89.0
    for _ in range(200):
        c = radians((lo + hi) / 2)                          # the base angle
        # B = (0, 0), C = (1, 0); D on CA with ∠DBC = c/2
        t, s = sin(c / 2) / cos(c / 2), sin(c) / cos(c)
        x = s / (s + t)
        D, A = (x, t * x), (0.5, s / 2)
        lo, hi = (degrees(c), hi) if hypot(*D) < 1 else (lo, degrees(c))
    adb = degrees(atan2(A[1] - D[1], A[0] - D[0]) - atan2(-D[1], -D[0])) % 360
    adb = min(adb, 360 - adb)
    return round(adb / {'C': lo, 'A': 180 - 2 * lo}[other], 6)
