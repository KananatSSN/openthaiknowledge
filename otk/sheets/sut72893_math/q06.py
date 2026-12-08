"""ข้อ 6 — ∫₁² x/√(4 − x²) dx = √3 (ข้อ 5's family). The check substitutes x = R sin t.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0, "lo": 1.0, "u": 2.0}
ANSWER = math.sqrt(3)
VARIANTS = [{"lo": 0.0}, {"R": 3.0}, {"R": 1.5, "u": 1.0}]


def solve(R=2.0, lo=1.0, u=2.0):
    return math.sqrt(R * R - lo * lo) - math.sqrt(R * R - u * u)


def check(R=2.0, lo=1.0, u=2.0):
    return gauss(lambda x: R * math.sin(x), math.asin(lo / R), math.asin(u / R))
