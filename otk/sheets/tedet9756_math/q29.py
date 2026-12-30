"""ข้อ 29 — Four arcs of 30° with the radius 18: 12π · 18.

``check`` measures the arcs from the corner points; s is the edge 18."""
from fractions import Fraction
from cmath import phase
from math import pi, sqrt

PARAMS = {'s': 18}
ANSWER = 216
VARIANTS = [{'s': 12}]


def solve(s=18):
    return 4 * Fraction(s * s, 6)


def check(s=18):
    # E is above the middle, H to the right; both lie on the arc around B = 0
    E = complex(s / 2, sqrt(s * s - s * s / 4))
    H = complex(E.imag, E.real)
    arc = s * phase(E / H)
    return round(4 * arc * s / pi, 9)

