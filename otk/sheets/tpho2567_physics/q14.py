"""Theory 2 c: สัมประสิทธิ์กราเดียนต์ความดัน. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import BETA, MU0


def solve(current=500000.0, radius=0.0001):
    return BETA * current**2 / radius**4


def check(current=500000.0, radius=0.0001):
    # Obtain the coefficient from local J cross B balance at r=a/3.
    r = radius / 3
    density = current / (pi * radius**2)
    enclosed = density * pi * r * r
    field = MU0 * enclosed / (2 * pi * r)
    return density * field / r


PARAMS = {"current": 500000.0, "radius": 0.0001}
VARIANTS = [
    {"current": 250000.0, "radius": 0.0001},
    {"current": 750000.0, "radius": 0.0001},
    {"current": 1000000.0, "radius": 0.0001},
]
TOL = 1e-8
ANSWER = 1.591549430918953e+20
