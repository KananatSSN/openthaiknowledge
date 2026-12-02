"""Theory 2 e: ความดันเฉลี่ยเชิงปริมาตรของลำพลาสมา. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import MU0
from ._piston import integral


def solve(current=500000.0, radius=0.0001):
    return MU0 * current**2 / (8 * pi**2 * radius**2)


def check(current=500000.0, radius=0.0001):
    weighted = integral(
        lambda s: MU0 * current**2 * (radius**2 - s * s) / (4 * pi**2 * radius**4) * 2 * pi * s,
        0,
        radius,
    )
    return weighted / (pi * radius**2)


PARAMS = {"current": 500000.0, "radius": 0.0001}
VARIANTS = [
    {"current": 250000.0, "radius": 0.0001},
    {"current": 750000.0, "radius": 0.0001},
    {"current": 1000000.0, "radius": 0.0001},
]
TOL = 1e-8
ANSWER = 397887357729.7384
