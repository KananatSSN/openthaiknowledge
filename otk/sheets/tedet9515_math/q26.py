"""ข้อ 26 — Half of the circle is 12π.

``check`` measures the unrolled way for each radius; w is the 15."""
from math import hypot, pi, sqrt

PARAMS = {'w': 15}
ANSWER = 12
VARIANTS = [{'w': 41}]


def solve(w=15):
    return sqrt(w * w - 81)


def check(w=15):
    return min(range(1, 200), key=lambda r: abs(hypot(9 * pi, pi * r) - w * pi))

