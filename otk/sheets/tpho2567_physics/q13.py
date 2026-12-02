"""Theory 2 b: แรงแม่เหล็กต่อชิ้นปริมาตรพลาสมา. SI unless the argument name states mm/cm/fm."""

from math import pi, cos, sin
from ._zpinch import MU0


def solve(current=500000.0, radius=0.0001, radial=5e-05, thickness=1e-07, angle=0.01, length=0.01):
    return MU0 * current**2 * radial**2 * thickness * angle * length / (2 * pi**2 * radius**4)


def check(current=500000.0, radius=0.0001, radial=5e-05, thickness=1e-07, angle=0.01, length=0.01):
    import numpy as np

    theta = 0.37
    current_density = current / (pi * radius**2)
    cell_current = current_density * radial * angle * thickness
    field = MU0 * current * radial / (2 * pi * radius**2)
    tangent = np.array([-sin(theta), cos(theta), 0.0])
    radial_direction = np.array([cos(theta), sin(theta), 0.0])
    force = np.cross([0.0, 0.0, cell_current * length], field * tangent)
    assert np.dot(force, radial_direction) < 0
    return float(np.linalg.norm(force))


PARAMS = {
    "current": 500000.0,
    "radius": 0.0001,
    "radial": 5e-05,
    "thickness": 1e-07,
    "angle": 0.01,
    "length": 0.01,
}
VARIANTS = [
    {
        "current": 500000.0,
        "radius": 0.0001,
        "radial": 2e-05,
        "thickness": 1e-07,
        "angle": 0.01,
        "length": 0.01,
    },
    {
        "current": 500000.0,
        "radius": 0.0001,
        "radial": 6e-05,
        "thickness": 1e-07,
        "angle": 0.01,
        "length": 0.01,
    },
    {
        "current": 500000.0,
        "radius": 0.0001,
        "radial": 8e-05,
        "thickness": 1e-07,
        "angle": 0.01,
        "length": 0.01,
    },
]
TOL = 1e-8
ANSWER = 3.978873577297383
