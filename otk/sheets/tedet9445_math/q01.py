"""ข้อ 1 — The triangle over n has the angles 60°, 180° − 110° and x.

``check`` turns along the directions of the two lines; b is the 110°."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'b': 110}
ANSWER = 50
VARIANTS = [{'b': 100}]


def solve(b=110):
    return 180 - 60 - (180 - b)


def check(b=110):
    left = rect(1, radians(180 + 60))            # goes down to the left
    right = -rect(1, radians(b))                 # goes down to the right
    return round(degrees(abs(phase(right / left))), 9)

