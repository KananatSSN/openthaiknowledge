"""ข้อ 34 — The roads are 4.5 km apart, and AD sin θ = 4.5: AD = 7.5 km.

``check`` finds the horizontal part first."""
import math
from fractions import Fraction

PARAMS = {'bc': (9, 2), 'sin': (3, 5)}
ANSWER = 7.5
VARIANTS = [{'bc': (6, 1)}, {'sin': (4, 5)}, {'sin': (5, 13), 'bc': (10, 1)}]


def solve(bc=(9, 2), sin=(3, 5)):
    return Fraction(*bc) / Fraction(*sin)


def check(bc=(9, 2), sin=(3, 5)):
    s, h = sin[0] / sin[1], bc[0] / bc[1]
    along = h * math.sqrt(1 - s * s) / s
    return math.hypot(along, h)
