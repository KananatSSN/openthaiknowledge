"""ข้อ 29 — With the side s, s²(2 + √3) = 100, so ∠POQ = 30° and the shaded part is 100π/12 − 25 = 25π/3 − 25: 25 + 3 + 25 = 53.

``check`` measures the figure; r is the radius."""
from fractions import Fraction
from math import atan2, pi, sin, sqrt

PARAMS = {'r': 10}
ANSWER = 53
VARIANTS = [{'r': 6}]


def solve(r=10):
    f = Fraction(r * r, 12)
    return f.numerator + f.denominator + r * r // 4


def check(r=10):
    lo, hi = 0.0, float(r)
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (s / 2) ** 2 + (s * sqrt(3) / 2 + s) ** 2 < r * r else (lo, s)
    angle = 2 * atan2(lo / 2, lo * sqrt(3) / 2 + lo)
    area = r * r * (angle - sin(angle)) / 2
    for b in range(1, 30):
        for c in range(1, 200):
            a = (area + c) * b / pi
            f = Fraction(round(a), b)
            if abs(a - round(a)) < 1e-7 and f.denominator == b:
                return f.numerator + b + c

