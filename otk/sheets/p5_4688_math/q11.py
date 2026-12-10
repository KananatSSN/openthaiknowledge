"""ข้อ 11 — ten blocks of 22 × 11 × 6 make 14,520 cm³ (option 3).

The answer is width × length × height, times 10. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 22, 'b': 11, 'c': 6, 'k': 10, 'div': 1}
ANSWER = 14520
VARIANTS = [{'k': 12}, {'c': 8}, {'a': 20, 'b': 15, 'k': 6}]


def solve(a=22, b=11, c=6, k=10, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=22, b=11, c=6, k=10, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
