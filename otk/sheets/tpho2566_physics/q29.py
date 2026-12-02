"""Theory 3 h: พลังงานอ้างอิงของแผ่นโลหะ. SI units; numerical adaptation."""

from ._quantum import E


def solve(potential=0.0):
    return 0.0 if potential == 0 else -E * potential


def check(potential=0.0):
    # Work on one electron moving through a uniform potential gradient.
    distance = 2.0
    field = -potential / distance
    force = -E * field
    return -force * distance


PARAMS = {"potential": 0.0}
VARIANTS = [{"potential": -0.02}, {"potential": 0.01}, {"potential": 0.03}]
TOL = 1e-8
ANSWER = 0.0
