"""Theory 3 i: orbit radius R = M (beta^2 + 4) cos phi / (8 rho C beta l^2), independent of v. Mass g, l cm."""

from math import cos, radians

from . import q25


def solve(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, phi_deg=30.0):
    mass, length = mass_g / 1000, length_cm / 100
    return mass * (beta**2 + 4) * cos(radians(phi_deg)) / (8 * rho * c_lift * beta * length**2)


def check(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, phi_deg=30.0):
    # R = v / Omega with Omega from the integrated torque and inertia, at any v.
    v = 17.0
    params = dict(mass_g=mass_g, length_cm=length_cm, beta=beta, rho=rho, c_lift=c_lift, v=v, phi_deg=phi_deg)
    return v / q25.check(**params)


PARAMS = {"mass_g": 100.0, "length_cm": 15.0, "beta": 0.2, "rho": 1.2, "c_lift": 0.5, "phi_deg": 30.0}
VARIANTS = [
    {"mass_g": 80.0, "length_cm": 12.0, "beta": 0.25, "rho": 1.2, "c_lift": 0.4, "phi_deg": 20.0},
    {"mass_g": 150.0, "length_cm": 20.0, "beta": 0.15, "rho": 1.1, "c_lift": 0.6, "phi_deg": 45.0},
    {"mass_g": 60.0, "length_cm": 10.0, "beta": 0.3, "rho": 1.3, "c_lift": 0.5, "phi_deg": 60.0},
]
TOL = 1e-7
ANSWER = solve(**PARAMS)
