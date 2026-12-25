"""ข้อ 15 — the curves come closest at the rim: (3, √8) and (√8, 3), at the distance √2(3 − √8) = 3√2 − 4.

17 is ``R``. ``check`` samples both curves inside the disc."""
import math

PARAMS = {'R': 17}
ANSWER = 3 * math.sqrt(2) - 4
VARIANTS = [{'R': 3}, {'R': 7}, {'R': 1}]


def solve(R):
    return math.sqrt(R + 1) - math.sqrt(R - 1)


def check(R):
    top = math.asinh(math.sqrt((R - 1) / 2))
    T = [top * k / 60 for k in range(-60, 61)]
    p = [(math.cosh(t), math.sinh(t)) for t in T]
    # the other branches give the same distances by symmetry
    return min(math.dist(a, (s * y, s * x)) for a in p for x, y in p for s in (1, -1))
