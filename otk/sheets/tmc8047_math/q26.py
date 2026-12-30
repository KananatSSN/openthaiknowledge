"""ข้อ 26 — ∠DBC + ∠DCB = (180° − 78°)/3 = 34°, and ∠EDB and ∠FDC are both exterior angles of BDC: 2 · 34° = 68°.

``check`` finds D with coordinates; a is the angle at A."""
from math import atan2, degrees, radians, tan

PARAMS = {'a': 78}
ANSWER = 68
TOL = 1e-6
VARIANTS = [{'a': 60}]


def solve(a=78):
    return 2 * (180 - a) / 3


def check(a=78):
    b = 0.55 * (180 - a)
    c = 180 - a - b
    s, t = tan(radians(b / 3)), tan(radians(c / 3))
    x = t / (s + t)                                         # B(0, 0), C(1, 0)
    y = s * x
    between = degrees(atan2(-y, 1 - x) - atan2(-y, -x)) % 360
    return 2 * (180 - between)

