"""ข้อ 12 — fifty blocks of 35 × 40 × 6 make 420,000 cm³ (option 3).

The answer is width × length × height, times 50. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 35, 'b': 40, 'c': 6, 'k': 50, 'div': 1}
ANSWER = 420000
VARIANTS = [{'k': 30}, {'c': 5}, {'a': 25, 'b': 30, 'k': 40}]


def solve(a=35, b=40, c=6, k=50, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=35, b=40, c=6, k=50, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
