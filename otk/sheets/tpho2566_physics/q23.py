"""Theory 3 b: ความจุเรขาคณิตต่อพื้นที่. SI units; numerical adaptation."""

from ._quantum import EPS0


def solve(relative=3.9, depth=3e-07):
    return relative * EPS0 / depth


def check(relative=3.9, depth=3e-07):
    # Second difference of field energy per area versus voltage.
    def energy(voltage):
        field = voltage / depth
        return 0.5 * relative * EPS0 * field**2 * depth

    return energy(1) + energy(-1) - 2 * energy(0)


PARAMS = {"relative": 3.9, "depth": 3e-07}
VARIANTS = [
    {"relative": 1.95, "depth": 3e-07},
    {"relative": 4.68, "depth": 3e-07},
    {"relative": 7.02, "depth": 3e-07},
]
TOL = 1e-8
ANSWER = 0.00011510199999999998
