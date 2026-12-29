"""ข้อ 76 — The radii are m/2 and m/√2, so b/a = 2 for every m.

``check`` works out both areas for the sample m."""
import math

PARAMS = {'m': 6}
ANSWER = 2
VARIANTS = [{'m': 1}, {'m': 10}, {'m': 2.5}]


def solve(m=6):
    return math.sqrt(2) ** 2


def check(m=6):
    inside = math.pi * (m / 2) ** 2
    outside = math.pi * (math.hypot(m, m) / 2) ** 2
    return outside / inside
