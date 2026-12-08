"""Theory 3 g: ความหนาแน่นผลึกเมื่อ f=1.5 A^(1/5). g/cm^3."""

from math import pi

from ._matter import A0, MP


def solve(mass_number=60):
    return mass_number ** 0.4 * MP / (27 * A0**3) / 1000


def check(mass_number=60):
    # Build f first, then use the packing-fraction route and convert units.
    radius = 1.5 * mass_number ** 0.2 * A0
    density = mass_number * MP / (4 * pi * radius**3 / 3) * pi / 6  # kg/m^3
    return density * 1000 / 100**3  # g per cm^3


PARAMS = {"mass_number": 60}
VARIANTS = [{"mass_number": 12}, {"mass_number": 56}, {"mass_number": 200}]
TOL = 1e-12
ANSWER = solve(**PARAMS)
