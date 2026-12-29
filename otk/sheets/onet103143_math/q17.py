"""ข้อ 17 — The smallest angle is opposite 7: its cosine is 24/25 and the other acute angle has cosine 7/25 = 0.28, nearest 74°, so it is 16°.

The answer is the nearest whole number of degrees among the options. ``check`` computes the arcsine."""
import math

COS = {72: 0.309, 73: 0.292, 74: 0.276, 75: 0.259}
PARAMS = {'sides': (7, 24, 25)}
ANSWER = 16
VARIANTS = [{'sides': (3, 10, math.sqrt(109))}, {'sides': (1, 3.6, math.hypot(1, 3.6))}]


def solve(sides=(7, 24, 25)):
    short, _, longest = sorted(sides)
    return 90 - min(COS, key=lambda a: abs(COS[a] - short / longest))


def check(sides=(7, 24, 25)):
    short, _, longest = sorted(sides)
    angle = math.degrees(math.asin(short / longest))
    return min((15, 16, 17, 18), key=lambda a: abs(a - angle))
