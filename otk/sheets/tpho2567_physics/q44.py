"""Experiment 3 (theory note): ตำแหน่งสมดุลไม่เสถียร x_cm=R/(sqrt2 tan(theta)) เมื่อ beta=2theta (cm)."""

from math import cos, radians, sin, sqrt, tan


def solve(angle_deg=3.0, radius_cm=1.25):
    return radius_cm / (sqrt(2) * tan(radians(angle_deg)))


def check(angle_deg=3.0, radius_cm=1.25):
    # Centre height z(l) = l sin(theta) + sqrt(R^2 - l^2 sin^2(beta/2)) with
    # beta = 2 theta: the rails rise from the meeting point and widen, so the
    # ball sinks between them. The unstable point is the maximum of z; find
    # the sign change of dz/dl by bisection, then x = l cos(theta).
    theta = radians(angle_deg)
    s = sin(theta)

    def slope(length):
        return s - length * s * s / sqrt(radius_cm**2 - (length * s) ** 2)

    lo, hi = 0.0, radius_cm / s * (1 - 1e-12)
    for _ in range(200):
        mid = (lo + hi) / 2
        if slope(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2 * cos(theta)


PARAMS = {"angle_deg": 3.0, "radius_cm": 1.25}
VARIANTS = [{"angle_deg": 1.2, "radius_cm": 1.25}, {"angle_deg": 5.0, "radius_cm": 1.25}, {"angle_deg": 2.0, "radius_cm": 1.5}]
TOL = 1e-8
ANSWER = solve(**PARAMS)
