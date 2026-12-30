"""ข้อ 2 — ∠BEC = 90° + A/2 = 2A.

``check`` measures the angle at the incentre for whole-degree angles; m is the factor 2."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 60
VARIANTS = [{'m': 5}]


def solve(m=2):
    return Fraction(90) / (m - Fraction(1, 2))


def check(m=2):
    out = []
    for a in range(1, 170):
        b = (180 - a) * 0.4                      # any split of the other two angles
        c = 180 - a - b
        if abs(180 - b / 2 - c / 2 - m * a) < 1e-9:
            out.append(a)
    return out[0] if len(out) == 1 else None

