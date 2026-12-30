"""ข้อ 10 — The triangle is isosceles: 50 − 35.

``check`` uses coordinates; s is the 35."""
from math import cos, radians, sin, tan

PARAMS = {'s': 35}
ANSWER = 15
VARIANTS = [{'s': 28}]


def solve(s=35):
    return 50 - s


def check(s=35):
    out = set()
    for deg in (50, 70, 110):
        # A = 0 with the sides 50 along the x axis and s downwards under the angle deg
        h, w = s * sin(radians(deg)), s * cos(radians(deg))
        x = h / tan(radians(deg / 2))            # where the bisector meets the other long side
        out.add(round(w + 50 - x, 9))
    return out.pop() if len(out) == 1 else None

