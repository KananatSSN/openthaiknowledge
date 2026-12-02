"""Theory 1 a: แรงจากแก๊สไอโซเทอร์มอล. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import log
from ._piston import KB


def solve(particles=1e20, temperature=300.0, position=0.2):
    return particles * KB * temperature / position


def check(particles=1e20, temperature=300.0, position=0.2):
    # Force from the derivative of the isothermal effective potential.
    h = position * 1e-5
    energy = lambda x: -particles * KB * temperature * log(x)
    return -(energy(position + h) - energy(position - h)) / (2 * h)


PARAMS = {"particles": 1e20, "temperature": 300.0, "position": 0.2}
VARIANTS = [
    {"particles": 6.999999999999999e19, "temperature": 300.0, "position": 0.2},
    {"particles": 1.3e20, "temperature": 300.0, "position": 0.2},
    {"particles": 1.7e20, "temperature": 300.0, "position": 0.2},
]
TOL = 1e-08
ANSWER = 2.07
