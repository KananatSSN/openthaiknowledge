"""ข้อ 10 — Where the lines BA and CD meet at T, TB < TC, so AD > TD − TA > 32 − 18 = 14.

``check`` searches convex quadrilaterals; a is the 32."""
from math import cos, floor, radians, sin, sqrt

PARAMS = {'a': 32}
ANSWER = 15
VARIANTS = [{'a': 30}]


def solve(a=32):
    return a - 18 + 1


def check(a=32):
    low = 99.0
    for b in range(2, 90, 2):
        for c in range(1, b):
            T = 180 - b - c                  # B, C and the angle T of the big triangle
            for bc in range(20, 400, 4):
                tb, tc = bc * sin(radians(c)) / sin(radians(T)), bc * sin(radians(b)) / sin(radians(T))
                if tb > a and tc > 18:
                    p, r = tb - a, tc - 18
                    low = min(low, sqrt(p * p + r * r - 2 * p * r * cos(radians(T))))
    return floor(low) + 1

