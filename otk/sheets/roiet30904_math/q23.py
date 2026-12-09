"""ข้อ 23 — a circle of diameter 42 has area 22/7 × 21² = 1386; with x + z = 578, the middle part y is 808.

The answer is y (π = 22/7). ``check`` uses the diameter's half-disc split: z is the half-disc below the slanted diameter, so y = 693 − x."""

from fractions import Fraction

PARAMS = {'d': 42, 'xz': 578}
ANSWER = 808
VARIANTS = [{'xz': 700}, {'d': 28, 'xz': 300}, {'d': 14, 'xz': 100}]
NOTE = 'Assumes π = 22/7.'


def solve(d=42, xz=578):
    area = Fraction(22, 7) * Fraction(d, 2) ** 2
    v = area - xz
    return int(v) if v.denominator == 1 else float(v)


def check(d=42, xz=578):
    half = Fraction(22, 7) * Fraction(d, 2) ** 2 / 2
    x = xz - half
    v = half - x
    return int(v) if v.denominator == 1 else float(v)
