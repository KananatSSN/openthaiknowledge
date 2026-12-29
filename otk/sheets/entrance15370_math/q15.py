"""ข้อ 15 — centre (−2, 3), r = √2; focus (6, −5): 8√2 − √2.

``check`` walks round the circle to the nearest point."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'e': 11}
ANSWER = 9.899494936611665
VARIANTS = [{'e': 5}, {'e': -5}]


def solve(e=11):
    # x² − 12x + 4y + 52 = 0 is (x − 6)² = −4(y + 4)
    return hypot(6 + 2, -5 - 3) - sqrt(13 - e)


def check(e=11):
    r = sqrt(4 + 9 - e)
    # the focus is as far from (4, −5) and (8, −5) on the parabola as they are from y = −3
    fx, fy = 6, -5
    assert all(abs(hypot(x - fx, y - fy) - (-3 - y)) < 1e-9 for x in (4, 7, 8) for y in (-(x * x - 12 * x + 52) / 4,))
    return min(hypot(-2 + r * cos(k * pi / 720) - fx, 3 + r * sin(k * pi / 720) - fy) for k in range(1440))
