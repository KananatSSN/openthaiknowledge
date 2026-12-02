"""Theory 3 g: ขีดแบ่งการแยกระดับพลังงาน. SI units; numerical adaptation."""

from math import sqrt
from ._quantum import M, H, KB, bisect_increasing


def solve(temperature=300.0):
    return sqrt(3 * H**2 / (8 * M * KB * temperature))


def check(temperature=300.0):
    # Smallest adjacent gap is E2-E1; find its equality with kBT.
    def residual(width):
        e1 = H**2 / (8 * M * width**2)
        e2 = 4 * e1
        return KB * temperature - (e2 - e1)

    return bisect_increasing(residual, 1e-12, 1e-5)


PARAMS = {"temperature": 300.0}
VARIANTS = [{"temperature": 150.0}, {"temperature": 360.0}, {"temperature": 540.0}]
TOL = 1e-8
ANSWER = 6.607051718236478e-09
