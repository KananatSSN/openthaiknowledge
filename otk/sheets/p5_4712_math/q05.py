"""ข้อ 5 — fifteen bricks of 7 × 14 × 6 make 8,820 cm³ (option 2).

The answer is width × length × height, times 15. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 7, 'b': 14, 'c': 6, 'k': 15, 'div': 1}
ANSWER = 8820
VARIANTS = [{'k': 20}, {'c': 5}, {'a': 8, 'b': 16, 'k': 10}]


def solve(a=7, b=14, c=6, k=15, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=7, b=14, c=6, k=15, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
