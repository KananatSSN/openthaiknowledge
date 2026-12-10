"""ข้อ 11 — with side s and EG at height h, BF ⊥ FC gives (s − f)² = h(s − h), so BF² = s(s − h) = 64 and [AEG] = ½·s(s − h) = 32.

The answer is [AEG] for BF = k. ``check`` builds F for a chosen square and EG height and scales."""

from fractions import Fraction

PARAMS = {'k': 8}
ANSWER = 32
VARIANTS = [{'k': 6}, {'k': 10}, {'k': 3}]
TOL = 1e-9
NOTE = 'The answer does not depend on where EG is drawn; the check picks one height.'


def solve(k=8):
    v = Fraction(k * k, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(k=8):
    import math
    s, h = 1.0, 0.37
    f = s - math.sqrt(h * (s - h))
    bf = math.hypot(s - f, s - h)
    area = (s - h) * s / 2
    v = area * (k / bf) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
