"""ข้อ 19 — depth = 840 ÷ (6 × 12) = 35/3 ≈ 11.67 m (option 4).

The answer is the depth. The item asks for the number sentence; the answer records its value. ``check`` divides in floats."""

from fractions import Fraction

PARAMS = {'V': 840, 'w': 6, 'ln': 12}
ANSWER = 11.666666666666666
VARIANTS = [{'V': 720}, {'w': 7}, {'V': 96, 'w': 4, 'ln': 8}]
TOL = 1e-9


def solve(V=840, w=6, ln=12):
    v = Fraction(V, w * ln)
    return int(v) if v.denominator == 1 else float(v)


def check(V=840, w=6, ln=12):
    return V / w / ln
