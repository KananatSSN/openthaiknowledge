"""Theory 1 c: อัตราเร็วลูกสูบแนวนอน. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import log, sqrt
from ._piston import integral
from ._piston import KB


def solve(particles=1e20, temperature=300.0, mass=0.1, initial=0.1, position=0.2):
    return sqrt(2 * particles * KB * temperature / mass * log(position / initial))


def check(particles=1e20, temperature=300.0, mass=0.1, initial=0.1, position=0.2):
    # Integrate v dv/dx=F/M, then recover the positive velocity.
    squared = integral(lambda x: 2 * particles * KB * temperature / (mass * x), initial, position)
    return squared**0.5


PARAMS = {"particles": 1e20, "temperature": 300.0, "mass": 0.1, "initial": 0.1, "position": 0.2}
VARIANTS = [
    {
        "particles": 6.999999999999999e19,
        "temperature": 300.0,
        "mass": 0.1,
        "initial": 0.1,
        "position": 0.2,
    },
    {"particles": 1.3e20, "temperature": 300.0, "mass": 0.1, "initial": 0.1, "position": 0.2},
    {"particles": 1.7e20, "temperature": 300.0, "mass": 0.1, "initial": 0.1, "position": 0.2},
]
TOL = 1e-08
ANSWER = 2.39567498944167
