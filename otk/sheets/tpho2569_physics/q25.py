"""Theory 3 h: precession rate Omega = 8 rho C beta l^2 v / (M (beta^2 + 4) cos phi). Mass g, l cm, phi degrees."""

from math import cos, hypot, radians

from ._boomerang import inertia, lift_and_torque


def solve(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, v=20.0, phi_deg=30.0):
    mass, length = mass_g / 1000, length_cm / 100
    return 8 * rho * c_lift * beta * length**2 * v / (mass * (beta**2 + 4) * cos(radians(phi_deg)))


def check(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, v=20.0, phi_deg=30.0):
    # Omega = tau / (L cos phi), with tau and I from the integrals; omega cancels.
    omega, length = 55.0, length_cm / 100
    _, (tx, ty) = lift_and_torque(rho, c_lift, beta, length, omega, v)
    spin = inertia(mass_g / 1000, length, beta) * omega
    return hypot(tx, ty) / (spin * cos(radians(phi_deg)))


PARAMS = {"mass_g": 100.0, "length_cm": 15.0, "beta": 0.2, "rho": 1.2, "c_lift": 0.5, "v": 20.0, "phi_deg": 30.0}
VARIANTS = [
    {"mass_g": 80.0, "length_cm": 12.0, "beta": 0.25, "rho": 1.2, "c_lift": 0.4, "v": 15.0, "phi_deg": 20.0},
    {"mass_g": 150.0, "length_cm": 20.0, "beta": 0.15, "rho": 1.1, "c_lift": 0.6, "v": 25.0, "phi_deg": 45.0},
    {"mass_g": 60.0, "length_cm": 10.0, "beta": 0.3, "rho": 1.3, "c_lift": 0.5, "v": 10.0, "phi_deg": 60.0},
]
TOL = 1e-7
ANSWER = solve(**PARAMS)
