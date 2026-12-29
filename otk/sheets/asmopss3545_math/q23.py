"""ข้อ 23 — The heights are 600√3·tan 30° = 600 m and 600√3·tan 60° = 1800 m: 1200 m in 2400 s.

``check`` uses the sine rule between the two lines of sight."""
from math import radians, sin, sqrt, tan

PARAMS = {'minutes': 40}
ANSWER = 0.5
VARIANTS = [{'minutes': 20}]


def solve(minutes=40):
    d = 600 * sqrt(3)
    return d * (tan(radians(60)) - tan(radians(30))) / (60 * minutes)


def check(minutes=40):
    first = 600 * sqrt(3) / sin(radians(60))    # line of sight at 8.00
    return first * sin(radians(30)) / sin(radians(30)) / (60 * minutes)
