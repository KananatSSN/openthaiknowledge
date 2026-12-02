"""Theory 1 e: ความถี่การสั่นไอโซเทอร์มอลเล็กน้อย. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import sqrt
from ._piston import KB


def solve(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    return gravity * sqrt(mass / (particles * KB * temperature))


def check(particles=1e20, temperature=300.0, mass=0.1, gravity=9.8):
    b = particles * KB * temperature / (mass * gravity)
    h = b * 1e-5
    acceleration = lambda x: particles * KB * temperature / (mass * x) - gravity
    return (-(acceleration(b + h) - acceleration(b - h)) / (2 * h)) ** 0.5


PARAMS = {"particles": 1e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8}
VARIANTS = [
    {"particles": 6.999999999999999e19, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.3e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
    {"particles": 1.7e20, "temperature": 300.0, "mass": 0.1, "gravity": 9.8},
]
TOL = 1e-06
ANSWER = 4.816437234393306
