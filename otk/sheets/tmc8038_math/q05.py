"""ข้อ 5 — The angles of the pentagon are 108°: ∠STC = 72°, ∠TSC = 180° − 72° − 60° = 48° and ∠RSA = 180° − 108° − 48° = 24°, half of it.

``check`` uses coordinates; the answer is the ratio, turned = True takes ∠TSC : ∠RSA."""
from fractions import Fraction
from math import atan2, cos, degrees, pi, sin

PARAMS = {'turned': False}
ANSWER = Fraction(1, 2)
VARIANTS = [{'turned': True}]


def solve(turned=False):
    inner = 180 - Fraction(360, 5)
    tsc = 180 - (180 - inner) - 60
    rsa = 180 - inner - tsc
    return tsc / rsa if turned else rsa / tsc


def check(turned=False):
    # regular pentagon P, T, S, R, Q with PT on the x-axis
    pts, x, y = [], 0.0, 0.0
    for k in range(5):
        pts.append((x, y))
        x, y = x + cos(2 * pi * k / 5), y + sin(2 * pi * k / 5)
    t, s, r = pts[1], pts[2], pts[3]

    def angle(p, v, q):
        d = abs(degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0])))
        return min(d, 360 - d)
    down = (s[0] + cos(-pi / 3), s[1] + sin(-pi / 3))       # the side AC goes down to the right under 60°
    up = (2 * s[0] - down[0], 2 * s[1] - down[1])
    rsa, tsc = angle(r, s, up), angle(t, s, down)
    return Fraction(tsc / rsa if turned else rsa / tsc).limit_denominator(100)

