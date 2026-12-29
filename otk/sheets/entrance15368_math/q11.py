"""ข้อ 11 — r = 2, P = (−1, 0) and Q = (−1 − √2, 2 − √2): 2 + (2 − √2)².

``check`` walks along the line from the centre."""
from math import cos, pi, sin, sqrt

PARAMS = {'y': 2}                               # centre (−1, y)
ANSWER = 2.3431457505076194
VARIANTS = [{'y': 3}, {'y': 4}]


def solve(y=2):
    return y * y * (2 - sqrt(2))


def check(y=2):
    for turn in (pi / 4, 5 * pi / 4):
        qx, qy = -1 + y * cos(turn), y + y * sin(turn)
        if qx < 0 < qy:
            return (qx + 1) ** 2 + qy ** 2
