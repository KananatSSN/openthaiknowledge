"""Theory 2 d: ความดันที่รัศมีภายในลำพลาสมา. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import MU0
from ._piston import integral


def solve(current=500000.0, radius=0.0001, radial=5e-05):
    return MU0 * current**2 * (radius**2 - radial**2) / (4 * pi**2 * radius**4)


def check(current=500000.0, radius=0.0001, radial=5e-05):
    # Integrate the inward Lorentz force density from r to the vacuum edge.
    density = current / (pi * radius**2)
    return integral(lambda s: density * (MU0 * current * s / (2 * pi * radius**2)), radial, radius)


PARAMS = {"current": 500000.0, "radius": 0.0001, "radial": 5e-05}
VARIANTS = [
    {"current": 500000.0, "radius": 0.0001, "radial": 2e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 6e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 8e-05},
]
TOL = 1e-8
ANSWER = 596831036594.6075
