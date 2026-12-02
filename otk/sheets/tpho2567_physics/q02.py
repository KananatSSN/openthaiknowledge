"""Theory 1 b: งานไอโซเทอร์มอลที่กระทำต่อลูกสูบ. Numerical adaptation; source model assumptions stated in sheet metadata."""

from math import log
from ._piston import integral
from ._piston import KB


def solve(particles=1e20, temperature=300.0, initial=0.1, position=0.2):
    return particles * KB * temperature * log(position / initial)


def check(particles=1e20, temperature=300.0, initial=0.1, position=0.2):
    return integral(lambda x: particles * KB * temperature / x, initial, position)


PARAMS = {"particles": 1e20, "temperature": 300.0, "initial": 0.1, "position": 0.2}
VARIANTS = [
    {"particles": 6.999999999999999e19, "temperature": 300.0, "initial": 0.1, "position": 0.2},
    {"particles": 1.3e20, "temperature": 300.0, "initial": 0.1, "position": 0.2},
    {"particles": 1.7e20, "temperature": 300.0, "initial": 0.1, "position": 0.2},
]
TOL = 1e-08
ANSWER = 0.2869629327518174
