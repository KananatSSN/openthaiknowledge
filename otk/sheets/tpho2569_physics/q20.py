"""Theory 3 c: transverse air speed on wing 1, v_t = omega r + v cos(theta). Angles in degrees."""

from math import cos, radians

from ._boomerang import transverse


def solve(v=20.0, omega=60.0, theta_deg=30.0, r=0.1):
    return omega * r + v * cos(radians(theta_deg))


def check(v=20.0, omega=60.0, theta_deg=30.0, r=0.1):
    return transverse(v, omega, radians(theta_deg), r)


PARAMS = {"v": 20.0, "omega": 60.0, "theta_deg": 30.0, "r": 0.1}
VARIANTS = [
    {"v": 15.0, "omega": 50.0, "theta_deg": 60.0, "r": 0.12},
    {"v": 25.0, "omega": 80.0, "theta_deg": 0.0, "r": 0.05},
    {"v": 10.0, "omega": 40.0, "theta_deg": 45.0, "r": 0.15},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
