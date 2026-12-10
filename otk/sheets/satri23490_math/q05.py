"""ข้อ 5 — a = 13/7 + (28/9 ÷ (35/16 × 56/45)) = 13/7 + 8/7 = 3 and b = 9 ÷ (25/4) × 25/6 = 6: a + b = 9.

The answer is a + b. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'m': 4, 'n': (25, 6)}
ANSWER = 9
VARIANTS = [{'n': (25, 3)}, {'m': 5, 'n': (1, 1)}, {'n': (5, 2)}]


def solve(m=4, n=(25, 6)):
    a = 1 + Fraction(6, 7) + (3 + Fraction(1, 9)) / ((2 + Fraction(3, 16)) * (Fraction(9, 5) - Fraction(5, 9)))
    b = 9 / (8 - 7 / (6 - 5 / (m - Fraction(3, 2)))) * Fraction(*n)
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(m=4, n=(25, 6)):
    a = 1 + 6 / 7 + (3 + 1 / 9) / ((2 + 3 / 16) * (1 + 4 / 5 - 5 / 9))
    b = 9 / (8 - 7 / (6 - 5 / (m - 3 / 2))) * n[0] / n[1]
    v = a + b
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 9)
