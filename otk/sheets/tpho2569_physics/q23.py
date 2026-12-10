"""Theory 3 f: net torque about the hub tau = (2/3) rho C beta l^4 omega v (in the plane, along v)."""

from math import hypot

from ._boomerang import lift_and_torque


def solve(rho=1.2, c_lift=0.5, beta=0.2, length=0.15, omega=60.0, v=20.0):
    return 2 / 3 * rho * c_lift * beta * length**4 * omega * v


def check(rho=1.2, c_lift=0.5, beta=0.2, length=0.15, omega=60.0, v=20.0):
    _, (tx, ty) = lift_and_torque(rho, c_lift, beta, length, omega, v, theta=1.1)
    return hypot(tx, ty)


PARAMS = {"rho": 1.2, "c_lift": 0.5, "beta": 0.2, "length": 0.15, "omega": 60.0, "v": 20.0}
VARIANTS = [
    {"rho": 1.2, "c_lift": 0.4, "beta": 0.25, "length": 0.12, "omega": 50.0, "v": 15.0},
    {"rho": 1.1, "c_lift": 0.6, "beta": 0.15, "length": 0.2, "omega": 80.0, "v": 25.0},
    {"rho": 1.3, "c_lift": 0.5, "beta": 0.3, "length": 0.1, "omega": 40.0, "v": 10.0},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
