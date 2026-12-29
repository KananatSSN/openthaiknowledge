"""ข้อ 30 — AB = 5, AC = 5√3/2, BC = 5/2 and a right angle at C; AB · BC = −|BC|² = −25/4.

``check`` places C on the circle."""
from math import atan2, cos, hypot, pi, sin, sqrt

PARAMS = {'v4': 25 * sqrt(3) / 4}               # the value claimed in option 4
ANSWER = '4'
VARIANTS = [{'v4': -25 / 4}]


def solve(v4=25 * sqrt(3) / 4):
    return 'ไม่มี' if abs(v4 + 25 / 4) < 1e-9 else '4'


def check(v4=25 * sqrt(3) / 4):
    t = atan2(2 - 5, 1 + 3)
    e = t + pi / 6                              # the way from A to C, 30° from AB
    k = 4 * cos(e) - 3 * sin(e)                 # it meets the circle on AB where AC = AB · direction
    ac = (k * cos(e), k * sin(e))
    bc = (ac[0] - 4, ac[1] + 3)
    v = (hypot(*ac) - 5 * sqrt(3) / 2, hypot(*bc) - 5 / 2, ac[0] * bc[0] + ac[1] * bc[1], 4 * bc[0] - 3 * bc[1] - v4)
    return ', '.join(str(i) for i, x in enumerate(v, 1) if abs(x) > 1e-9) or 'ไม่มี'
