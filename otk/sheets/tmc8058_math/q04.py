"""ข้อ 4 — (150° − 135° + 120°)/(−60° + 45° − 30°) = 135/(−45) = −3.

``check`` evaluates in radians; s is the sign inside all the brackets."""
from math import acos, asin, sqrt

PARAMS = {'s': -1}
ANSWER = -3
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return (150 - 135 + 120) / (-60 + 45 - 30) if s < 0 else (30 - 45 + 60) / (60 - 45 + 30)


def check(s=-1):
    v = [s * sqrt(3) / 2, s * sqrt(2) / 2, s / 2]
    return (acos(v[0]) - acos(v[1]) + acos(v[2])) / (asin(v[0]) - asin(v[1]) + asin(v[2]))
