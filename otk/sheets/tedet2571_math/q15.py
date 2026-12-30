"""ข้อ 15 — The bisector passes through the centre of the square on BD, so CFED is half the square.

``check`` draws the figure for several positions of A; s is the 26 cm."""
from fractions import Fraction
from math import cos, sin

PARAMS = {'s': 26}
ANSWER = 338
VARIANTS = [{'s': 30}]


def solve(s=26):
    return Fraction(s * s, 2)


def check(s=26):
    out = set()
    for t in (0.4, 0.9, 1.3):
        # A on the circle with the diameter BD, B = 0, D = s
        A = complex(s / 2 + s / 2 * cos(t), s / 2 * sin(t))
        way = -A / abs(A) + (s - A) / abs(s - A)          # the bisector of the right angle
        C = A + way * (A.imag / -way.imag)
        F = A + way * ((A.imag + s) / -way.imag)
        out.add(round(((s - C.real) + (s - F.real)) / 2 * s, 6))
    return out.pop() if len(out) == 1 else None

