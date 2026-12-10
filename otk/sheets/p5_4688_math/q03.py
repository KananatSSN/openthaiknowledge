"""ข้อ 3 — 14 × 20 × 3 = 840 m³ (option 4).

The answer is width × length × height. ``check`` builds the base by adding the width row by row in tenths, then stacks layers a tenth thick."""

from fractions import Fraction

PARAMS = {'a': 14, 'b': 20, 'c': 3, 'k': 1, 'div': 1}
ANSWER = 840
VARIANTS = [{'a': 15}, {'c': 2}, {'a': 15, 'b': 25}]


def solve(a=14, b=20, c=3, k=1, div=1):
    v = Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) * k / div
    return int(v) if v.denominator == 1 else float(v)


def check(a=14, b=20, c=3, k=1, div=1):
    base = Fraction(0)
    for _ in range(round(b * 10)):
        base += Fraction(str(a)) / 10
    vol = Fraction(0)
    for _ in range(round(c * 10)):
        vol += base / 10
    v = vol * k / div
    return int(v) if v.denominator == 1 else float(v)
