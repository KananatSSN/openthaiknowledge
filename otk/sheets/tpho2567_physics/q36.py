"""Experiment 1 (theory note): epsilon=(2/5)k^2 ของทรงกลมตันกลิ้งบนรางคู่ห่าง L."""

from math import sqrt


def solve(radius_cm=1.25, spacing_cm=2.0):
    return 0.4 * radius_cm**2 / (radius_cm**2 - spacing_cm**2 / 4)


def check(radius_cm=1.25, spacing_cm=2.0):
    # Energy route: the ball turns about the line through both contacts, at
    # distance h from the centre, so v = omega*h and
    # KE = (1/2)Mv^2 (1 + I/(M h^2)); epsilon is the extra fraction.
    mass, speed = 1.0, 1.0
    radius = radius_cm / 100
    h = sqrt(radius**2 - (spacing_cm / 200) ** 2)
    inertia = 0.4 * mass * radius**2
    omega = speed / h
    kinetic = 0.5 * mass * speed**2 + 0.5 * inertia * omega**2
    return kinetic / (0.5 * mass * speed**2) - 1


PARAMS = {"radius_cm": 1.25, "spacing_cm": 2.0}
VARIANTS = [
    {"radius_cm": 1.47, "spacing_cm": 2.5},
    {"radius_cm": 1.25, "spacing_cm": 1.0},
    {"radius_cm": 2.0, "spacing_cm": 3.0},
]
TOL = 1e-12
ANSWER = solve(**PARAMS)
