"""ข้อ 20 — an equilateral triangle of side 3.5 cm and a 2.25 cm tail: 10.5 + 2.25 = 12.75 cm of wire (option 4).

The answer is the length. ``check`` walks the wire's corners in coordinates.
"""

import math

PARAMS = {"side": 3.5, "tail": 2.25}
ANSWER = 12.75
VARIANTS = [{"side": 2.0}, {"tail": 0.0}, {"side": 5.0, "tail": 1.5}]
TOL = 1e-9


def solve(side=3.5, tail=2.25):
    return 3 * side + tail


def check(side=3.5, tail=2.25):
    A, B = (0.0, 0.0), (side, 0.0)
    C = (side / 2, side * math.sqrt(3) / 2)
    u = ((C[0] - A[0]) / side, (C[1] - A[1]) / side)
    D = (C[0] + tail * u[0], C[1] + tail * u[1])
    path = [A, B, C, A, C, D]                     # round the triangle, then along AC beyond C
    return sum(math.dist(p, q) for p, q in zip(path, path[1:])) - side
