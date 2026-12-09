"""ข้อ 7 — regular hexagon of side 4; the midpoints of alternate sides are 6 apart (apothem 2√3 times √3), so the triangle is (√3/4)·36 = 9√3
(option 5).

The answer is the area. ``check`` places the hexagon and uses the shoelace formula.
"""

import math

PARAMS = {"s": 4.0}
ANSWER = 9 * math.sqrt(3)
VARIANTS = [{"s": 2.0}, {"s": 6.0}, {"s": 1.0}]
TOL = 1e-9


def solve(s=4.0):
    side = s * math.sqrt(3) / 2 * math.sqrt(3)
    return math.sqrt(3) / 4 * side * side


def check(s=4.0):
    V = [(s * math.cos(math.pi * k / 3), s * math.sin(math.pi * k / 3)) for k in range(6)]
    M = [((V[k][0] + V[(k + 1) % 6][0]) / 2, (V[k][1] + V[(k + 1) % 6][1]) / 2) for k in (0, 2, 4)]
    return abs(sum(M[i][0] * M[(i + 1) % 3][1] - M[(i + 1) % 3][0] * M[i][1] for i in range(3))) / 2
