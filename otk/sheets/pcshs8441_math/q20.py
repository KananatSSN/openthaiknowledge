"""ข้อ 20 — cutting 30 cm squares from 120 × 150 leaves a 60 × 90 base and 30 cm sides: 162000 cm³ = 162 litres.

The answer is the litres. Sizes are in centimetres. ``check`` subtracts the corners from the sheet and folds."""

from fractions import Fraction

PARAMS = {'w': 120, 'ln': 150, 'c': 30}
ANSWER = 162
VARIANTS = [{'c': 20}, {'w': 100}, {'w': 90, 'ln': 120, 'c': 15}]


def solve(w=120, ln=150, c=30):
    v = Fraction((w - 2 * c) * (ln - 2 * c) * c, 1000)
    return int(v) if v.denominator == 1 else float(v)


def check(w=120, ln=150, c=30):
    sheet = w * ln - 4 * c * c
    base = sheet - 2 * c * (w - 2 * c) - 2 * c * (ln - 2 * c)
    v = Fraction(base * c, 1000)
    return int(v) if v.denominator == 1 else float(v)
