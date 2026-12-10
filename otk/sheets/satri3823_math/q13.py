"""ข้อ 13 — the rectangle is 7 × 15 (perimeter 44); a 44-unit circle has radius 7 and area (22/7) × 49 = 154.

The answer is the circle's area with π = 22/7 (the choices print square metres). ``check`` searches the radius."""

from fractions import Fraction

PARAMS = {'area': 105, 'w': 7}
ANSWER = 154
VARIANTS = [{'area': 259}, {'w': 3, 'area': 24}, {'area': 182}]
NOTE = 'Variants keep the radius a whole or half number.'


def solve(area=105, w=7):
    p = 2 * (w + Fraction(area, w))
    r = p / (2 * Fraction(22, 7))
    v = Fraction(22, 7) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(area=105, w=7):
    p = 2 * (w + area / w)
    r = next(k / 2 for k in range(1, 10 ** 4) if abs(2 * 22 / 7 * k / 2 - p) < 1e-9)
    v = 22 / 7 * r * r
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
