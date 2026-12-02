"""Theory 2 g: ความดันแก๊สจากความหนาแน่นเชิงเส้นอิเล็กตรอน. SI unless the argument name states mm/cm/fm."""

from math import pi
from ._zpinch import KB


def solve(density_cm=1e17, radius_mm=0.1, temperature=55600000.0):
    return 2 * density_cm * 100 * KB * temperature / (pi * (radius_mm * 1e-3) ** 2)


def check(density_cm=1e17, radius_mm=0.1, temperature=55600000.0):
    # Count electrons and singly charged hydrogen ions in a 1 cm slice.
    electrons = density_cm
    particles = 2 * electrons
    volume = pi * (radius_mm / 1000) ** 2 * 0.01
    return particles * KB * temperature / volume


PARAMS = {"density_cm": 1e17, "radius_mm": 0.1, "temperature": 55600000.0}
VARIANTS = [
    {"density_cm": 5e16, "radius_mm": 0.1, "temperature": 55600000.0},
    {"density_cm": 1.5e17, "radius_mm": 0.1, "temperature": 55600000.0},
    {"density_cm": 2e17, "radius_mm": 0.1, "temperature": 55600000.0},
]
TOL = 1e-8
ANSWER = 488465618942.1978
