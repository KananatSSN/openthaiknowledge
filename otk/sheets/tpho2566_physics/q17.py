"""Theory 2 h: มุมฟาราเดย์จากดัชนีสองโหมด. Authored numerical adaptation; see sheet metadata for conventions."""

from math import pi, cos, sin, atan2


def solve(left=1.6, right=1.4, length=1e-06, wavelength=5e-07):
    return pi * (left - right) * length / wavelength


def check(left=1.6, right=1.4, length=1e-06, wavelength=5e-07):
    kl, kr = 2 * pi * left / wavelength, 2 * pi * right / wavelength
    carrier = (kl + kr) * length / 2
    ex = (cos(kl * length - carrier) + cos(kr * length - carrier)) / 2
    ey = (sin(kl * length - carrier) - sin(kr * length - carrier)) / 2
    return atan2(ey, ex)


PARAMS = {"left": 1.6, "right": 1.4, "length": 1e-06, "wavelength": 5e-07}
VARIANTS = [
    {"left": 1.6, "right": 1.4, "length": 3.5e-07, "wavelength": 5e-07},
    {"left": 1.6, "right": 1.4, "length": 6e-07, "wavelength": 5e-07},
    {"left": 1.6, "right": 1.4, "length": 7.5e-07, "wavelength": 5e-07},
]
TOL = 1e-08
ANSWER = 1.2566370614359184
