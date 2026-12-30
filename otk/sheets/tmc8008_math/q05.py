"""ข้อ 5 — The part above MN outside the upper half-disc fits into the empty half of the lower part: half of the square is π + 2, so the square is 2 · 5.14 = 10.28.

``check`` adds the shaded strips; extra is the 2 in π + 2."""
from math import sqrt

PARAMS = {'extra': 2}
ANSWER = 10.28
TOL = 1e-6
VARIANTS = [{'extra': 3}]


def solve(extra=2):
    return 2 * (3.14 + extra)


def check(extra=2):
    # the square has the side 2; at every x the strip runs from one arc to the other
    n, area = 1000, 0.0
    for i in range(n):
        x = -1 + (i + 0.5) * 2 / n
        upper, lower = 2 - sqrt(1 - x * x), 1 - sqrt(1 - x * x)
        area += (upper - lower) * 2 / n
    return 4 / area * (3.14 + extra)

