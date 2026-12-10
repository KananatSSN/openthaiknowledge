"""ข้อ 5–6 — ∫_lo^u x/√(R² − x²) dx (R = 2) = √(R² − lo²) − √(R² − u²); ข้อ 5 (0 to 2): 2. The check substitutes x = R sin t.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0, "lo": 0.0, "u": 2.0}
ANSWER = 2.0
VARIANTS = [{"lo": 1.0}, {"R": 3.0}, {"R": 1.0, "u": 0.5}]


def solve(R=2.0, lo=0.0, u=2.0):
    return math.sqrt(R * R - lo * lo) - math.sqrt(R * R - u * u)


def check(R=2.0, lo=0.0, u=2.0):
    return gauss(lambda x: R * math.sin(x), math.asin(lo / R), math.asin(u / R))
