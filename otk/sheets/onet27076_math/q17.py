"""ข้อ 17 — The triangle with the 40 m is isosceles, so the line of sight is 40 m and the height 40 · sin 60° = 20√3.

``check`` takes the difference of the two distances; d is the 40."""
from math import radians, sqrt, tan

PARAMS = {'d': 40}
ANSWER = 34.64101615137754
TOL = 1e-09
VARIANTS = [{'d': 60}]


def solve(d=40):
    return d * sqrt(3) / 2


def check(d=40):
    return d / (1 / tan(radians(30)) - 1 / tan(radians(60)))

