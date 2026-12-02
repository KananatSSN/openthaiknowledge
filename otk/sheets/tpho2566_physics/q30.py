"""Theory 3 i: พลังงานไฟฟ้าของอิเล็กตรอนในกราฟีน. SI units; numerical adaptation."""

from ._quantum import EPS0, E


def solve(density=5000000000000.0, relative=3.9, depth=3e-07):
    return E**2 * density * depth / (relative * EPS0)


def check(density=5000000000000.0, relative=3.9, depth=3e-07):
    surface_charge = E * density
    field = surface_charge / (relative * EPS0)
    potential = -field * depth
    return -E * potential


PARAMS = {"density": 5000000000000.0, "relative": 3.9, "depth": 3e-07}
VARIANTS = [
    {"density": 2500000000000.0, "relative": 3.9, "depth": 3e-07},
    {"density": 6000000000000.0, "relative": 3.9, "depth": 3e-07},
    {"density": 9000000000000.0, "relative": 3.9, "depth": 3e-07},
]
TOL = 1e-8
ANSWER = 1.11483901235426e-21
