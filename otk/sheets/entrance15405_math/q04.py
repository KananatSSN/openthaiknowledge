"""ข้อ 4 — A secant is at least 1; sec 75° = 3.86. The others follow from cos 15° = sin 105° = (√2 + √6)/4.

``check`` works the values out."""
from math import cos, radians, sin, sqrt

PARAMS = {'value': 0.6021}                      # the value in statement 3
ANSWER = '3'
VARIANTS = [{'value': 3.8637}]


def solve(value=0.6021):
    return 'ไม่มี' if abs(value - (sqrt(6) + sqrt(2))) < 1e-4 else '3'


def check(value=0.6021):
    c, s = cos(radians(15)), sin(radians(105))
    a, b = (sqrt(2) + sqrt(6)) / 4, 2 * sqrt(2) / (1 + sqrt(3))
    d = (c - a, s - a, 1 / cos(radians(75)) - value, 1 / c - b, 1 / s - b)
    return ', '.join(str(i) for i, v in enumerate(d, 1) if abs(v) > 1e-4) or 'ไม่มี'
