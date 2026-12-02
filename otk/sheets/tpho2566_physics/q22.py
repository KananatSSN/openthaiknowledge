"""Theory 3 a: ความหนาแน่นอิเล็กตรอนแบบคลาสสิก. SI units; numerical adaptation."""

from ._quantum import EPS0, E, bisect_increasing


def solve(voltage=0.01, relative=3.9, depth=3e-07):
    return relative * EPS0 * voltage / (E * depth)


def check(voltage=0.01, relative=3.9, depth=3e-07):
    eps = relative * EPS0
    return bisect_increasing(
        lambda n: E * n * depth / eps - voltage, 0, 2 * eps * voltage / (E * depth)
    )


PARAMS = {"voltage": 0.01, "relative": 3.9, "depth": 3e-07}
VARIANTS = [
    {"voltage": 0.005, "relative": 3.9, "depth": 3e-07},
    {"voltage": 0.012, "relative": 3.9, "depth": 3e-07},
    {"voltage": 0.018000000000000002, "relative": 3.9, "depth": 3e-07},
]
TOL = 1e-8
ANSWER = 7184893882646.691
