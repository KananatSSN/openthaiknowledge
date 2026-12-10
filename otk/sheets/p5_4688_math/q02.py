"""ข้อ 2 — 10 × 15 × 8 = 1,200 cm³ (option 3).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 10, 'b': 15, 'c': 8, 'k': 1, 'div': 1}
ANSWER = 1200
VARIANTS = [{'a': 12}, {'c': 9}, {'a': 12, 'b': 20}]


def solve(a=10, b=15, c=8, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=10, b=15, c=8, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
