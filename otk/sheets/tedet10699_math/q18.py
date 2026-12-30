"""ข้อ 18 — b = 360° − 135° − (180° − a).

``check`` draws two triangles on the polygon and measures; n is the number of triangles 8."""
from fractions import Fraction
from cmath import phase, rect
from math import cos, degrees, pi, sin

PARAMS = {'n': 8}
ANSWER = 45
TOL = 1e-06
VARIANTS = [{'n': 6}]


def solve(n=8):
    return 360 - (180 - Fraction(360, n)) - 180


def check(n=8):
    # the outer corners of two triangles of height 2 on neighbouring sides of length 1
    r = 1 / (2 * sin(pi / n))
    mid = r * cos(pi / n)
    P = rect(r, pi / n)                          # the common corner
    X, Y = complex(mid + 2, 0), rect(mid + 2, 2 * pi / n)
    Q = rect(r, -pi / n)
    a = phase((P - X) / (Q - X))
    b = phase((Y - P) / (X - P))
    return round(degrees(abs(b) - abs(a)), 6)

