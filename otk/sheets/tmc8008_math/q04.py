"""ข้อ 4 — ∠B = ∠DAC and ∠BAC = 2∠DAC, so 3∠B = 180° − 123° = 57°, ∠B = 19° and ∠ADC = ∠BAC = 38°.

``check`` places D on BC by the similar triangles and measures; c is the angle at C."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'c': 123}
ANSWER = 38
TOL = 1e-6
VARIANTS = [{'c': 90}]


def solve(c=123):
    return 2 * (180 - c) / 3


def check(c=123):
    def angle(p, q, r):
        u, v = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
        return degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))
    a = (cos(radians(c)), sin(radians(c)))                      # C = (0, 0), CA = 1, B on the x-axis
    lo, hi = 1.0001, 1000.0
    for _ in range(200):
        b = (lo + hi) / 2
        d = (1 / b, 0)                                          # CD = CA²/CB
        lo, hi = (lo, b) if angle((0, 0), a, d) < angle((b, 0), a, d) else (b, hi)
    return angle(a, d, (0, 0))

