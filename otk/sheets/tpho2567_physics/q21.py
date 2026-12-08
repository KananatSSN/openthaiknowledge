"""Theory 3 a: พลังงานจลน์ของอิเล็กตรอนที่ถูกกักขัง. Energies in eV, radii in angstrom."""

from ._matter import ANG, EV, H, ME


def solve(eta=6.283185307179586, radius_ang=0.529):
    return H**2 / (2 * ME * eta**2 * (radius_ang * ANG) ** 2) / EV


def check(eta=6.283185307179586, radius_ang=0.529):
    # Wavelength -> momentum -> speed -> (1/2) m v^2.
    wavelength = eta * radius_ang * ANG
    speed = H / wavelength / ME
    return 0.5 * ME * speed**2 / EV


PARAMS = {"eta": 6.283185307179586, "radius_ang": 0.529}
VARIANTS = [
    {"eta": 3.0, "radius_ang": 0.5},
    {"eta": 4.0, "radius_ang": 1.0},
    {"eta": 5.0, "radius_ang": 0.8},
]
TOL = 1e-10
ANSWER = solve(**PARAMS)
