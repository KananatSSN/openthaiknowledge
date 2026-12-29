"""ข้อ 34 — The side s has s cos 60° = 2, so s = 4; C(8, 2√3) and D(6, 4√3) have the middle (7, 3√3).

``check`` walks round the hexagon."""
from math import cos, pi, sin, sqrt

PARAMS = {'a': 2}
ANSWER = '2'
VARIANTS = [{'a': 4}]
_O = ((7, 2 * sqrt(3)), (7, 3 * sqrt(3)), (8, 3 * sqrt(3)), (8, 4 * sqrt(3)))


def solve(a=2):
    p = (3.5 * a, 1.5 * a * sqrt(3))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - p[0]) + abs(o[1] - p[1]) < 1e-9) or '5'


def check(a=2):
    s = 1.0
    for _ in range(2):                          # the first round finds the side that puts F on the Y axis
        P = [(a, 0.0)]
        for k in range(5):
            P.append((P[-1][0] + s * cos(k * pi / 3), P[-1][1] + s * sin(k * pi / 3)))
        s = s * a / (a - P[5][0])
    if abs(P[5][0]) > 1e-9:
        return None
    m = ((P[2][0] + P[3][0]) / 2, (P[2][1] + P[3][1]) / 2)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o[0] - m[0]) + abs(o[1] - m[1]) < 1e-9) or '5'
