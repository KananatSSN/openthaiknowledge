"""Theory 2 g: กระแสที่สมดุลความดันเฉลี่ยของพลาสมา. SI unless the argument name states mm/cm/fm."""

from math import pi, sqrt
from ._zpinch import MU0, KB


def solve(density_cm=1e17, radius_mm=0.1, temperature=55600000.0):
    return sqrt(16 * pi * density_cm * 100 * KB * temperature / MU0)


def check(density_cm=1e17, radius_mm=0.1, temperature=55600000.0):
    # Solve the original average magnetic-pressure/thermal-pressure equation.
    radius = radius_mm / 1000
    thermal = 2 * density_cm * 100 * KB * temperature / (pi * radius**2)
    lo, hi = 0.0, 1e9
    for _ in range(120):
        current = (lo + hi) / 2
        if MU0 * current**2 / (8 * pi**2 * radius**2) < thermal:
            lo = current
        else:
            hi = current
    return (lo + hi) / 2


PARAMS = {"density_cm": 1e17, "radius_mm": 0.1, "temperature": 55600000.0}
VARIANTS = [
    {"density_cm": 1e17, "radius_mm": 0.05, "temperature": 55600000.0},
    {"density_cm": 1e17, "radius_mm": 0.2, "temperature": 55600000.0},
    {"density_cm": 1e17, "radius_mm": 0.30000000000000004, "temperature": 55600000.0},
]
TOL = 1e-8
ANSWER = 553996.3898799341
