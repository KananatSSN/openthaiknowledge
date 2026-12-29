"""ข้อ 83 — π·4·10 = 40π m³.

``check`` uses the side area times r/2."""
import math

PARAMS = {'h': 10, 'r': 2}
ANSWER = 40 * math.pi
VARIANTS = [{'h': 7}, {'r': 3}, {'h': 4, 'r': 5}]


def solve(h=10, r=2):
    return math.pi * r * r * h


def check(h=10, r=2):
    return (2 * math.pi * r) * h * r / 2
