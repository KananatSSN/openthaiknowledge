"""Theory 3 e: ความดันจากการกักขังอิเล็กตรอน P=-dEk/dV เมื่อ eta=2pi. Pa, radius in angstrom."""

from math import pi

from ._matter import ANG, H, ME, kinetic


def solve(radius_ang=0.529):
    return H**2 / (16 * pi**3 * ME * (radius_ang * ANG) ** 5)


def check(radius_ang=0.529):
    # Central finite difference of Ek with respect to the sphere volume V.
    def energy(volume):
        return kinetic(2 * pi, (3 * volume / (4 * pi)) ** (1 / 3))

    volume = 4 * pi * (radius_ang * ANG) ** 3 / 3
    step = volume * 1e-5
    return -(energy(volume + step) - energy(volume - step)) / (2 * step)


PARAMS = {"radius_ang": 0.529}
VARIANTS = [{"radius_ang": 0.3}, {"radius_ang": 1.0}, {"radius_ang": 2.0}]
TOL = 1e-8
ANSWER = solve(**PARAMS)
