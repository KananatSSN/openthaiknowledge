"""ข้อ 18 — ∠BAD = β and ∠DEB = 3β/2; BE = CA gives sin(3β/2) = cos β, so β = 36° and ∠DEB = 54°.

``check`` bisects β with coordinates; k is BE : CA."""
from math import acos, cos, degrees, hypot, radians, sin, sqrt

PARAMS = {'k': 1}
ANSWER = 54
VARIANTS = [{'k': 2 / sqrt(3)}]


def solve(k=1):
    # sin(3β/2) = cos β/k; k = 2/√3 is met by a bisection
    if k == 1:
        return 54
    lo, hi = 1.0, 60.0
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if k * sin(radians(1.5 * b)) < cos(radians(b)) else (lo, b)
    return round(1.5 * lo, 6)


def check(k=1):
    def build(t):
        # A = (0, 0), B = (cos β, 0), C = (0, sin β), D the middle of BC; E on AD with ∠ABE = β/2
        b = radians(t)
        B, D = (cos(b), 0.0), (cos(b) / 2, sin(b) / 2)
        m = sin(b / 2) / cos(b / 2)
        x = m * B[0] / (sin(b) / cos(b) + m)
        return B, D, (x, m * (B[0] - x)), sin(b)
    lo, hi = 1.0, 60.0
    for _ in range(200):
        t = (lo + hi) / 2
        B, D, E, ca = build(t)
        lo, hi = (t, hi) if hypot(B[0] - E[0], E[1]) > k * ca else (lo, t)
    B, D, E, ca = build(lo)
    u, v = (D[0] - E[0], D[1] - E[1]), (B[0] - E[0], -E[1])
    return round(degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v))), 6)
