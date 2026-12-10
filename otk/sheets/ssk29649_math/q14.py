"""ข้อ 1.14 — 50 → 62.5 → 53.125 → 58.4375 → 46.75: 3.25 kg less than week 1.

The answer is week 5 minus week 1. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'w': 50, 'ch': (25, -15, 10, -20)}
ANSWER = -3.25
VARIANTS = [{'w': 60}, {'ch': (20, -15, 10, -20)}, {'ch': (25, -15, 10, 0)}]
TOL = 1e-9


def solve(w=50, ch=(25, -15, 10, -20)):
    x = Fraction(w)
    for c in ch:
        x *= 1 + Fraction(c, 100)
    return float(x - w)


def check(w=50, ch=(25, -15, 10, -20)):
    x = float(w)
    for c in ch:
        x += x * c / 100
    return round(x - w, 9)
