"""ข้อ 138 — sin 3π/8 = cos π/8, so the modulus is 12/6 = 2 and the angle 7π/24 + π/8 + π/12 = π/2: 2i.

``check`` divides the complex numbers; k is the numerator 7 in 7π/24."""
from math import cos, pi, sin

PARAMS = {'k': 7}
ANSWER = (0, 2)
VARIANTS = [{'k': 19}]


def solve(k=7):
    angle = (k + 3 + 2) * pi / 24
    return 2 * cos(angle), 2 * sin(angle)


def check(k=7):
    z1 = 4 * complex(cos(k * pi / 24), sin(k * pi / 24))
    z2 = 3 * complex(sin(3 * pi / 8), sin(pi / 8))
    z3 = 6 * complex(cos(pi / 12), -sin(pi / 12))
    w = z1 * z2 / z3
    return w.real, w.imag
