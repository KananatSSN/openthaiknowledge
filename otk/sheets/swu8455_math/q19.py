"""ข้อ 19 — the base is 5-12-13 (area 30, perimeter 30): 2 × 30 + 30h = 810 gives h = 25 and a volume of 750 cm³.

The answer is the volume. ``check`` tries heights."""

from fractions import Fraction

PARAMS = {'hyp': 13, 'leg': 12, 'surface': 810}
ANSWER = 750
VARIANTS = [{'surface': 660}, {'hyp': 5, 'leg': 4, 'surface': 132}, {'hyp': 10, 'leg': 8, 'surface': 528}]


def solve(hyp=13, leg=12, surface=810):
    import math
    other = math.isqrt(hyp * hyp - leg * leg)
    area = Fraction(leg * other, 2)
    per = hyp + leg + other
    h = (surface - 2 * area) / per
    v = area * h
    return int(v) if v.denominator == 1 else float(v)


def check(hyp=13, leg=12, surface=810):
    import math
    other = math.sqrt(hyp * hyp - leg * leg)
    for i in range(1, 10 ** 4):
        h = i / 4
        if abs(leg * other + (hyp + leg + other) * h - surface) < 1e-9:
            v = leg * other / 2 * h
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
