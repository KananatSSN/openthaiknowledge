"""ข้อ 22 — a + b = 12 L of the two strengths and 0.3a + 0.8b = 0.4 × 15 = 6 give b = 4.8 L = 4,800 mL.

The answer is the 80% solution in millilitres. ``check`` tries every millilitre."""

from fractions import Fraction

PARAMS = {'p': 30, 'q': 80, 'water': 3, 'total': 15, 'final': 40}
ANSWER = 4800
VARIANTS = [{'final': 50}, {'water': 5}, {'p': 20, 'q': 70}]


def solve(p=30, q=80, water=3, total=15, final=40):
    mix = total - water
    b = Fraction(final * total - p * mix, q - p)
    v = b * 1000
    return int(v) if v.denominator == 1 else float(v)


def check(p=30, q=80, water=3, total=15, final=40):
    mix = (total - water) * 1000
    return next(b for b in range(mix + 1) if p * (mix - b) + q * b == final * total * 1000)
