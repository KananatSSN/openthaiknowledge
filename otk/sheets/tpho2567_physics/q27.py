"""Theory 3 f: ความหนาแน่นของผลึกลูกบอลแข็งเรียงแบบลูกบาศก์อย่างง่าย R=f a0. kg/m^3."""

from math import pi

from ._matter import A0, MP


def solve(mass_number=60, factor=3.0):
    return mass_number * MP / (2 * factor * A0) ** 3


def check(mass_number=60, factor=3.0):
    # Sphere density times the simple-cubic packing fraction pi/6.
    radius = factor * A0
    sphere = mass_number * MP / (4 * pi * radius**3 / 3)
    return sphere * pi / 6


PARAMS = {"mass_number": 60, "factor": 3.0}
VARIANTS = [
    {"mass_number": 12, "factor": 2.0},
    {"mass_number": 28, "factor": 2.5},
    {"mass_number": 100, "factor": 3.5},
]
TOL = 1e-12
ANSWER = solve(**PARAMS)
