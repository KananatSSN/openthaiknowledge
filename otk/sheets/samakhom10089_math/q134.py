"""ข้อ 134 — The bisector with negative slope is 7x + 4y − 78 = 0, √65 away from (3, −2): x² + y² − 6x + 4y − 52 = 0.

``check`` builds the bisector from unit direction vectors; h is the x-coordinate of the centre."""
from math import hypot

PARAMS = {'h': 3}
ANSWER = -52
VARIANTS = [{'h': 5}]


def solve(h=3):
    # constant term h² + 4 − r²
    return h * h + 4 - (7 * h - 86) ** 2 / 65


def check(h=3):
    # common point of the lines
    det = 3 * -12 - 5 * -4
    x0, y0 = (2 * -12 - -26 * -4) / det, (3 * -26 - 5 * 2) / det
    u, v = (4 / 5, 3 / 5), (12 / 13, 5 / 13)
    for sign in (1, -1):
        d = (u[0] + sign * v[0], u[1] + sign * v[1])
        if d[0] * d[1] < 0:
            r = abs((h - x0) * d[1] - (-2 - y0) * d[0]) / hypot(*d)
            return round(h * h + 4 - r * r, 9)
    raise ValueError('no bisector')
