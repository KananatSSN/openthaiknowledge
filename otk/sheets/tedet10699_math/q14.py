"""ข้อ 14 — The angles 50° and 60° leave the angles 40° and 30°.

``check`` measures the angle between the directions of the sides; a is the 130°."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 130}
ANSWER = 110
TOL = 1e-06
VARIANTS = [{'a': 125}]


def solve(a=130):
    return 180 - (90 - (180 - a)) - (90 - (180 - 120))


def check(a=130):
    # the left sheet is turned so that its left side makes 180° − a with the top side
    right_side_down = radians((180 - a) - 90)
    left_side_down = radians(180 + 90 - (180 - 120))
    u, v = rect(1, right_side_down), rect(1, left_side_down)
    return round(degrees(abs(phase(u / v))), 6)

