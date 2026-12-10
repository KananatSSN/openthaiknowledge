"""Theory 3 e: net lift F = rho C beta l^2 (2/3 omega^2 l^2 + v^2), independent of theta."""

from ._boomerang import lift_and_torque


def solve(rho=1.2, c_lift=0.5, beta=0.2, length=0.15, omega=60.0, v=20.0):
    return rho * c_lift * beta * length**2 * (2 / 3 * omega**2 * length**2 + v**2)


def check(rho=1.2, c_lift=0.5, beta=0.2, length=0.15, omega=60.0, v=20.0):
    return lift_and_torque(rho, c_lift, beta, length, omega, v, theta=0.7)[0]


PARAMS = {"rho": 1.2, "c_lift": 0.5, "beta": 0.2, "length": 0.15, "omega": 60.0, "v": 20.0}
VARIANTS = [
    {"rho": 1.2, "c_lift": 0.4, "beta": 0.25, "length": 0.12, "omega": 50.0, "v": 15.0},
    {"rho": 1.1, "c_lift": 0.6, "beta": 0.15, "length": 0.2, "omega": 80.0, "v": 25.0},
    {"rho": 1.3, "c_lift": 0.5, "beta": 0.3, "length": 0.1, "omega": 40.0, "v": 10.0},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
