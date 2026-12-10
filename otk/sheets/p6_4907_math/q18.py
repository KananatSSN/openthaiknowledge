"""ข้อ 18 — width = volume ÷ (length × depth) = 84000 ÷ (500 × 120) = 7/5 cm (option 1), with 5 m converted to 500 cm.

The answer is the width in cm. The item asks for the formula; the answer records its value. ``check`` tries widths in steps of 0.1 cm."""

from fractions import Fraction

PARAMS = {'V': 84000, 'depth': 120, 'length_m': 5}
ANSWER = 1.4
VARIANTS = [{'V': 120000}, {'depth': 70}, {'V': 600000, 'depth': 100, 'length_m': 3}]
TOL = 1e-9
NOTE = 'The width is only 1.4 cm, implausible for a pool, but it is what the stated numbers give.'


def solve(V=84000, depth=120, length_m=5):
    v = Fraction(V, 100 * length_m * depth)
    return int(v) if v.denominator == 1 else float(v)


def check(V=84000, depth=120, length_m=5):
    for t in range(1, 100000):
        w = t / 10
        if abs(w * 100 * length_m * depth - V) < 1e-6:
            return w
    return V / (100 * length_m * depth)
