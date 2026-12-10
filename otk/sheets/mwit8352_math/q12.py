"""ข้อ 12 — a trapezoid in a circle of radius 13 with parallel sides 24 and 10 (centre inside): the sides are 5 and 12 from the centre, so the
height is 17 and each leg √(7² + 17²) = 13√2; perimeter 34 + 26√2, a + b = 60.

The answer is a + b. ``solve`` uses the chord distances; ``check`` places the four corners on the circle and measures.
"""

import math

PARAMS = {"R": 13, "s1": 24, "s2": 10}
ANSWER = 60
VARIANTS = [{"R": 5, "s1": 8, "s2": 6}, {"R": 25, "s1": 48, "s2": 14}, {"R": 17, "s1": 30, "s2": 16}]


def solve(R=13, s1=24, s2=10):
    h = math.sqrt(R * R - (s1 / 2) ** 2) + math.sqrt(R * R - (s2 / 2) ** 2)
    leg2 = ((s1 - s2) / 2) ** 2 + h * h
    k = round(math.sqrt(leg2 / 2))
    return s1 + s2 + 2 * k if abs(2 * k * k - leg2) < 1e-9 else None


def check(R=13, s1=24, s2=10):
    y1 = math.sqrt(R * R - (s1 / 2) ** 2)
    y2 = -math.sqrt(R * R - (s2 / 2) ** 2)
    P = [(-s1 / 2, y1), (s1 / 2, y1), (s2 / 2, y2), (-s2 / 2, y2)]
    leg = math.dist(P[1], P[2])
    b = leg / math.sqrt(2)
    return s1 + s2 + 2 * round(b) if abs(b - round(b)) < 1e-9 else None
