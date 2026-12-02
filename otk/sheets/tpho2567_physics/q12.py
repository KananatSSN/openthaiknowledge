"""Theory 2 a: สนามแม่เหล็กภายในลำพลาสมา. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import MU0
from ._piston import integral


def solve(current=500000.0, radius=0.0001, radial=5e-05):
    return MU0 * current * radial / (2 * pi * radius**2)


def check(current=500000.0, radius=0.0001, radial=5e-05):
    if radial == 0:
        return 0.0
    enclosed = integral(lambda s: 2 * current * s / radius**2, 0, radial)
    return MU0 * enclosed / (2 * pi * radial)


PARAMS = {"current": 500000.0, "radius": 0.0001, "radial": 5e-05}
VARIANTS = [
    {"current": 500000.0, "radius": 0.0001, "radial": 2e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 6e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 8e-05},
]
TOL = 1e-8
ANSWER = 500.00000000000006
