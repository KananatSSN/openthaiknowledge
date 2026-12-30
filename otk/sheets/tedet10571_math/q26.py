"""ข้อ 26 — ∠QOB = 30°: 12π without 6π, with 3 for π.

``check`` adds thin sectors; r is the 12."""
from fractions import Fraction
from math import cos, pi, radians

PARAMS = {'r': 12}
ANSWER = 18
VARIANTS = [{'r': 8}]


def solve(r=12):
    return Fraction(r * r * 3, 12) - Fraction(r * r * 3, 24)


def check(r=12):
    n, area = 20000, 0.0
    for k in range(n):
        t = radians(30 + 30 * (k + 0.5) / n)
        area += (r * r - (r * cos(t)) ** 2) / 2 * radians(30) / n
    return round(area * 3 / pi, 5)

