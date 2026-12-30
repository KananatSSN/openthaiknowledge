"""ข้อ 19 — The turns add up to 180°, so the last one is 46°.

``check`` draws the last two parts with directions; a is the 57°."""
from cmath import phase, pi, rect
from math import degrees, radians

PARAMS = {'a': 57}
ANSWER = 134
TOL = 1e-06
VARIANTS = [{'a': 67}]


def solve(a=57):
    return 180 - (180 - 45 - a - 32)


def check(a=57):
    way = rect(1, pi)                            # to the left
    for turn in (45, a, 32):
        way *= rect(1, radians(turn))
    # the angle between the way back and the way on to the right
    return round(degrees(abs(phase(-way))), 6)

