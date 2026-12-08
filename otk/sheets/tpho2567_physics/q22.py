"""Theory 3 b: พลังงานรวมของอะตอมไฮโดรเจนในแบบจำลองการกักขัง. eV, angstrom."""

from math import pi

from ._matter import ANG, E, EPS0, EV, H, ME, coulomb_work


def solve(eta=6.283185307179586, radius_ang=0.529):
    r = radius_ang * ANG
    return (H**2 / (2 * ME * eta**2 * r**2) - E**2 / (4 * pi * EPS0 * r)) / EV


def check(eta=6.283185307179586, radius_ang=0.529):
    # Kinetic energy from the speed route; potential energy as minus the
    # quadrature work needed to pull the electron out to infinity.
    r = radius_ang * ANG
    speed = H / (eta * r) / ME
    return (0.5 * ME * speed**2 - coulomb_work(E**2, r)) / EV


PARAMS = {"eta": 6.283185307179586, "radius_ang": 0.529}
VARIANTS = [
    {"eta": 3.0, "radius_ang": 0.5},
    {"eta": 4.0, "radius_ang": 1.0},
    {"eta": 6.283185307179586, "radius_ang": 0.3},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
