"""ข้อ 28 — DAC = 48°, BFD = 60°.

``check`` computes with coordinates; a is the angle BAC."""
import math

PARAMS = {'a': 78}
ANSWER = 108
TOL = 1e-06
VARIANTS = [{'a': 70}]


def solve(a=78):
    c = 180 - a - 60
    return (90 - c) + (90 - 60 // 2)


def check(a=78):
    # D is the origin, A lies one unit above it
    bad = math.atan(1 / math.tan(math.radians(60)))
    b = -math.tan(bad)
    c = math.tan(math.radians(a) - bad)
    f = -b * math.tan(math.radians(30))
    return math.degrees(math.atan2(c, 1) + math.atan2(-b, f))

