"""ข้อ 24 — 72°, 108° and 108°.

``check`` measures the angles with coordinates; n is the number of sides."""
from fractions import Fraction
from math import atan2, cos, degrees, pi, sin

PARAMS = {'n': 5}
ANSWER = 288
VARIANTS = [{'n': 6}]


def solve(n=5):
    inside = 180 - Fraction(360, n)
    small = (180 - inside) / 2
    # a: less one small angle; b: triangle on a side; c: angle of the strip
    return (inside - small) + (180 - 2 * small) + inside


def check(n=5):
    at = lambda k: (cos(2 * pi * k / n), sin(2 * pi * k / n))


    def angle(p, q, r):
        a = atan2(p[1] - q[1], p[0] - q[0]) - atan2(r[1] - q[1], r[0] - q[0])
        return abs((degrees(a) + 180) % 360 - 180)


    # corners in order; the diagonals 0-2 and 1-3 cross in x
    p = [at(k) for k in range(4)]
    d = [p[2][0] - p[0][0], p[2][1] - p[0][1]]
    e = [p[3][0] - p[1][0], p[3][1] - p[1][1]]
    t = ((p[1][0] - p[0][0]) * e[1] - (p[1][1] - p[0][1]) * e[0]) / (d[0] * e[1] - d[1] * e[0])
    x = (p[0][0] + t * d[0], p[0][1] + t * d[1])
    # the edge of the strip at c runs along the far side of the fold: same angle as inside
    return round(angle(at(-1), p[0], p[2]) + angle(p[1], x, p[2]) + angle(p[0], p[1], p[2]), 6)

