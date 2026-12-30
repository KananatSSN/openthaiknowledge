"""ข้อ 13 — ADB and ADC are equal and make up 360° − 120° = 240°, so each is 120°, not 110°. The answer is the option number.

``check`` builds the triangle with coordinates; d is the 110."""
from math import acos, degrees, hypot, radians, tan

PARAMS = {'d': 110}
ANSWER = 4
VARIANTS = [{'d': 120}]


def solve(d=110):
    return 4 if d != (360 - 120) / 2 else None


def check(d=110):
    def angle(p, v, r):
        a, b = (p[0] - v[0], p[1] - v[1]), (r[0] - v[0], r[1] - v[1])
        return degrees(acos((a[0] * b[0] + a[1] * b[1]) / hypot(*a) / hypot(*b)))
    b, c, a = (-3, 0), (3, 0), (0, 5)
    p = (0, 3 * tan(radians(30)))
    assert abs(angle(b, p, c) - 120) < 1e-9
    ok = (hypot(b[0] - a[0], a[1]) == hypot(c[0] - a[0], a[1]), hypot(b[0] - p[0], p[1]) == hypot(c[0] - p[0], p[1]),
          abs(angle(p, b, c) - 30) < 1e-9, abs(angle(a, p, b) - d) < 1e-9)
    return next((k for k, v in enumerate(ok, 1) if not v), None)

