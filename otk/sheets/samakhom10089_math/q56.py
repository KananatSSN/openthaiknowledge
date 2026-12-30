"""ข้อ 56 — The whole path is (2π/3)/(1 − 5/7) = 7π/3, an angle of 7π/6 on radius 2: the point (−√3, −1).

``check`` walks minute by minute; the ratio is q/7."""
from math import cos, pi, sin, sqrt

PARAMS = {'q': 5}
ANSWER = (-sqrt(3), -1)
VARIANTS = [{'q': 3}]


def solve(q=5):
    angle = pi / 3 / (1 - q / 7)
    return 2 * cos(angle), 2 * sin(angle)


def check(q=5):
    point, step = complex(2, 0), 2 * pi / 3
    for _ in range(300):
        point *= complex(cos(step / 2), sin(step / 2))
        step *= q / 7
    return point.real, point.imag
