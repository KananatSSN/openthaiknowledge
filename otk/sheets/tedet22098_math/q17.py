"""ข้อ 17 — 68° + 8°.

``check`` measures with directions; b is the 82."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'b': 82}
ANSWER = 76
VARIANTS = [{'b': 80}]


def solve(b=82):
    return 68 + 90 - b


def check(b=82):
    steep = rect(1, radians(180 + 68))            # down along the steep path, from the upper left piece
    flat = rect(1, radians(90 + b))
    return round(degrees(phase(steep / flat)), 6)

