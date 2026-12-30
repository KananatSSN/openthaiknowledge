"""ข้อ 15 — Two quarter turns and 5π along the floor: 10π.

``check`` rolls the half disc in small steps; r is the 5 cm."""
from fractions import Fraction
from math import cos, pi, sin

PARAMS = {'r': 5}
ANSWER = 10
VARIANTS = [{'r': 8}]


def solve(r=5):
    return Fraction(r, 2) + r + Fraction(r, 2)


def check(r=5):
    n = 3000
    way, last = 0.0, None
    for k in range(n + 1):
        a = 2 * pi * k / n                        # angle turned
        if a <= pi / 2:                          # around the end of the diameter
            p = r - r * cos(a) + 1j * r * sin(a)
        elif a <= 3 * pi / 2:                    # on the arc
            p = r + r * (a - pi / 2) + 1j * r
        else:                                    # around the other end
            b = a - 3 * pi / 2
            p = r + r * pi + r * sin(b) + 1j * r * cos(b)
        if last is not None:
            way += abs(p - last)
        last = p
    return round(way / pi, 4)

