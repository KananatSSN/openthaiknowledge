"""Theory 3 j: with F sin(phi) = M g, a faster throw tilts the plane less, so R grows.

Returns R(v2)/R(v1) = cos(phi2)/cos(phi1) at fixed spin omega. Mass g, l cm.
"""

from math import asin, cos, hypot, pi, sin

from ._boomerang import G, bisect, inertia, lift_and_torque


def _cos_phi(mass, rho, c_lift, beta, length, omega, v):
    lift = rho * c_lift * beta * length**2 * (2 / 3 * omega**2 * length**2 + v**2)
    return cos(asin(mass * G / lift))


def solve(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, omega=60.0, v1=20.0, v2=25.0):
    mass, length = mass_g / 1000, length_cm / 100
    one = _cos_phi(mass, rho, c_lift, beta, length, omega, v1)
    two = _cos_phi(mass, rho, c_lift, beta, length, omega, v2)
    return two / one


def check(mass_g=100.0, length_cm=15.0, beta=0.2, rho=1.2, c_lift=0.5, omega=60.0, v1=20.0, v2=25.0):
    # Tilt from the vertical balance by bisection on the integrated lift; R = v / Omega.
    mass, length = mass_g / 1000, length_cm / 100
    spin = inertia(mass, length, beta) * omega

    def radius(v):
        lift, (tx, ty) = lift_and_torque(rho, c_lift, beta, length, omega, v)
        phi = bisect(lambda p: lift * sin(p) - mass * G, 0.0, pi / 2)
        return v / (hypot(tx, ty) / (spin * cos(phi)))

    return radius(v2) / radius(v1)


PARAMS = {"mass_g": 100.0, "length_cm": 15.0, "beta": 0.2, "rho": 1.2, "c_lift": 0.5, "omega": 60.0, "v1": 20.0, "v2": 25.0}
VARIANTS = [
    {"mass_g": 80.0, "length_cm": 15.0, "beta": 0.25, "rho": 1.2, "c_lift": 0.5, "omega": 60.0, "v1": 18.0, "v2": 24.0},
    {"mass_g": 120.0, "length_cm": 20.0, "beta": 0.15, "rho": 1.2, "c_lift": 0.6, "omega": 50.0, "v1": 20.0, "v2": 30.0},
    {"mass_g": 100.0, "length_cm": 15.0, "beta": 0.2, "rho": 1.2, "c_lift": 0.5, "omega": 70.0, "v1": 22.0, "v2": 26.0},
]
TOL = 1e-6
ANSWER = solve(**PARAMS)
