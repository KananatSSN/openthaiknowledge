"""ข้อ 4 — DA = DB, so ∠DAB = ∠DBA = 43°, and ∠DEB = 43° + 20° = 63° is an exterior angle of ABE.

``check`` uses coordinates; abe and dbe are the two angles."""
from math import atan2, degrees, radians, tan

PARAMS = {'abe': 20, 'dbe': 23}
ANSWER = 63
TOL = 1e-6
VARIANTS = [{'abe': 15, 'dbe': 20}]


def solve(abe=20, dbe=23):
    return 2 * abe + dbe


def check(abe=20, dbe=23):
    # A(0, 0), B(1, 0), C(0, h); E is where the ray from B meets AD
    h, t = tan(radians(abe + dbe)), tan(radians(abe))
    x = t / (h + t)                                         # AD: y = hx, BE: y = t(1 − x)
    y = h * x
    return degrees(atan2(h / 2 - y, 0.5 - x) - atan2(-y, 1 - x))

