"""ข้อ 16 — AC = AB = CD = CE and ∠ACE = 180° − 80° − 40° = 60°, so ACE is equilateral, ∠AED = 60° + 70° = 130° and a + b = 50°.

``check`` uses coordinates; abc is the 80."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'abc': 80}
ANSWER = 50
TOL = 1e-6
VARIANTS = [{'abc': 70}]


def solve(abc=80):
    # AC = CE and CE = CD, so ∠AEC = (180 − ∠ACE)/2 and ∠CED = (180 − ecd)/2
    ace = 180 - abc - 40
    return 180 - (180 - ace) / 2 - (180 - 40) / 2


def check(abc=80):
    # B(0, 0), AB = 1, C(2 cos ∠ABC, 0), D one further to the right, CE = 1
    a, c = (cos(radians(abc)), sin(radians(abc))), 2 * cos(radians(abc))
    d, e = (c + 1, 0.0), (c + cos(radians(40)), sin(radians(40)))

    def angle(p, v, q):
        t = abs(degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0])))
        return min(t, 360 - t)
    return angle(d, a, e) + angle(a, d, e)

