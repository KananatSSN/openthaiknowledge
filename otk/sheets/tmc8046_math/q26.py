"""ข้อ 26 — The angles at B and C of the triangles BEC and BFC add up to ∠B + ∠C = 102°, so the sum is 360° − 102° = 258°.

``check`` finds E and F with coordinates; a is the angle at A."""
from math import atan2, degrees, radians, tan

PARAMS = {'a': 78}
ANSWER = 258
TOL = 1e-6
VARIANTS = [{'a': 60}]


def solve(a=78):
    return 180 + a


def check(a=78):
    b = 0.55 * (180 - a)
    c = 180 - a - b
    total = 0.0
    for at_b, at_c in ((2 * b / 3, c / 3), (b / 3, 2 * c / 3)):
        s, t = tan(radians(at_b)), tan(radians(at_c))
        x = t / (s + t)                                     # B(0, 0), C(1, 0)
        y = s * x
        total += degrees(atan2(-y, 1 - x) - atan2(-y, -x)) % 360
    return total

