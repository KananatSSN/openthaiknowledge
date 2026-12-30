"""ข้อ 5 — Lines through the corners of x and y parallel to L₁ cut x + y into 25°, 56° and one pair of angles of 180°: 261°.

``check`` uses coordinates; top and bottom are the two angles."""
from math import atan2, cos, degrees, radians, sin

PARAMS = {'top': 25, 'bottom': 56}
ANSWER = 261
TOL = 1e-6
VARIANTS = [{'top': 40, 'bottom': 30}]


def solve(top=25, bottom=56):
    return 180 + top + bottom


def check(top=25, bottom=56):
    # L₁ is y = 5 and L₂ is y = 0
    p, s = (0.0, 5.0), (0.2, 0.0)
    q = (p[0] + 2 * cos(radians(top)), p[1] - 2 * sin(radians(top)))
    r = (s[0] + 2 * cos(radians(bottom)), 2 * sin(radians(bottom)))

    def angle(u, v, w):
        d = abs(degrees(atan2(u[1] - v[1], u[0] - v[0]) - atan2(w[1] - v[1], w[0] - v[0])))
        return min(d, 360 - d)
    return angle(p, q, r) + angle(q, r, s)

