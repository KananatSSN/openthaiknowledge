"""ข้อ 7 — right angle at C, D on AB with DE ⊥ BC and DF ⊥ AC: CEDF is a rectangle, so EF = CD-diagonal = √(2² + 3²) = √13.

The answer is EF. ``check`` builds a right triangle with D the midpoint of AB and measures EF.
"""

import math

PARAMS = {"DE": 2.0, "DF": 3.0}
ANSWER = math.sqrt(13)
VARIANTS = [{"DE": 3.0, "DF": 4.0}, {"DE": 1.0}, {"DF": 7.5}]
TOL = 1e-12


def solve(DE=2.0, DF=3.0):
    return math.hypot(DE, DF)


def check(DE=2.0, DF=3.0):
    A, B = (0.0, 2 * DE), (2 * DF, 0.0)             # C at the origin; D the midpoint of AB lies at distance DE from BC, DF from AC
    D = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    E = (D[0], 0.0)                               # foot of the perpendicular on BC
    F = (0.0, D[1])                               # foot of the perpendicular on AC
    assert math.isclose(math.dist(D, E), DE) and math.isclose(math.dist(D, F), DF)
    return math.dist(E, F)
