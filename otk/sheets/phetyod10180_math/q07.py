"""ข้อ 7 — tan 53° + tan 37° = 2/cos 16° and tan 53° − tan 37° = 2 tan 16°; the expression is 2.

``check`` computes it as printed; the last angle is half the difference."""
from math import cos, pi, sin, tan

PARAMS = {'b': 37}
ANSWER = 2
VARIANTS = [{'b': 30}]


def solve(b=37):
    r = pi / 180
    return (sin((53 + b) * r) - 1 + cos((53 - b) * r)) / (cos(53 * r) * cos(b * r))


def check(b=37):
    u, v = tan(53 * pi / 180), tan(b * pi / 180)
    return u + v - (u - v) * tan((53 - b) * pi / 360)
