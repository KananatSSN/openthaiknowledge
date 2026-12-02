"""Theory 2 c: กราเดียนต์ความดันแบบมีเครื่องหมาย. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import MU0


def solve(current=500000.0, radius=0.0001, radial=5e-05):
    return -MU0 * current**2 * radial / (2 * pi**2 * radius**4)


def check(current=500000.0, radius=0.0001, radial=5e-05):
    # Differentiate the independently integrated boundary-value profile.
    step = radius * 1e-5
    pressure = lambda s: MU0 * current**2 * (radius**2 - s * s) / (4 * pi**2 * radius**4)
    return (pressure(radial + step) - pressure(radial - step)) / (2 * step)


PARAMS = {"current": 500000.0, "radius": 0.0001, "radial": 5e-05}
VARIANTS = [
    {"current": 500000.0, "radius": 0.0001, "radial": 2e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 6e-05},
    {"current": 500000.0, "radius": 0.0001, "radial": 8e-05},
]
TOL = 1e-8
ANSWER = -7957747154594766.0
