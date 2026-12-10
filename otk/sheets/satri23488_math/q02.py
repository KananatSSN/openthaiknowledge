"""ข้อ 2 — a box of A (125 g) is 2.5 servings with 7.5 g protein, 30 kcal; a box of B (100 g) is 10/3 servings with 20 g fat, 180 kcal:
150 kcal apart.

The answer is the difference. ``check`` works per gram."""

from fractions import Fraction

PARAMS = {'a': (125, 50, 3), 'b': (100, 30, 6), 'kcal': (9, 4)}
ANSWER = 150
VARIANTS = [{'a': (150, 50, 3)}, {'b': (120, 30, 6)}, {'kcal': (8, 4)}]


def solve(a=(125, 50, 3), b=(100, 30, 6), kcal=(9, 4)):
    pa = Fraction(a[0], a[1]) * a[2] * kcal[1]
    fb = Fraction(b[0], b[1]) * b[2] * kcal[0]
    v = abs(fb - pa)
    return int(v) if v.denominator == 1 else float(v)


def check(a=(125, 50, 3), b=(100, 30, 6), kcal=(9, 4)):
    pa = a[0] * (a[2] / a[1]) * kcal[1]
    fb = b[0] * (b[2] / b[1]) * kcal[0]
    v = abs(fb - pa)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
