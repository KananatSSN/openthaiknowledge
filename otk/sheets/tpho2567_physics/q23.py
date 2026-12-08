"""Theory 3 c: รัศมีที่ทำให้พลังงานรวมต่ำสุด. Radius in angstrom."""

from math import pi

from ._matter import ANG, E, EPS0, H, ME, kinetic, minimise


def solve(eta=6.283185307179586):
    return 4 * pi * EPS0 * H**2 / (eta**2 * ME * E**2) / ANG


def check(eta=6.283185307179586):
    # Golden-section minimum of the total energy E(r).
    def energy(r):
        return kinetic(eta, r) - E**2 / (4 * pi * EPS0 * r)

    radius, _ = minimise(energy, 1e-13, 1e-8)
    return radius / ANG


PARAMS = {"eta": 6.283185307179586}
VARIANTS = [{"eta": 3.0}, {"eta": 4.0}, {"eta": 5.0}]
TOL = 1e-7
ANSWER = solve(**PARAMS)
